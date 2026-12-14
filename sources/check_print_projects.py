"""Check the actual native 3MF meshes against their color-separated STL sources.

Uses only the standard library. This is not slicing or physical fit validation.
Run from any directory: python sources/check_print_projects.py
"""
from pathlib import Path
from collections import Counter
import json
import struct
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
NS = '{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}'
PROD = '{http://schemas.microsoft.com/3dmanufacturing/production/2015/06}'


def transform(value):
    if value is None:
        return [1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0]
    values = [float(v) for v in value.split()]
    if len(values) == 9:
        values += [0, 0, 0]
    if len(values) != 12:
        raise ValueError('Invalid component transform')
    return values


def apply(v, m):
    return tuple(sum(v[j] * m[j * 3 + i] for j in range(3)) + m[9 + i] for i in range(3))


def key(triangle):
    return tuple(sorted(tuple(round(x, 3) for x in v) for v in triangle))


def stl_triangles(path):
    data = path.read_bytes()
    count = struct.unpack_from('<I', data, 80)[0]
    if len(data) != 84 + count * 50:
        raise ValueError(f'Invalid binary STL: {path}')
    triangles = []
    for i in range(count):
        xyz = struct.unpack_from('<9f', data, 84 + i * 50 + 12)
        triangles.append(key([xyz[j:j + 3] for j in (0, 3, 6)]))
    return Counter(triangles)


def check_project(path):
    checked = 0
    with zipfile.ZipFile(path) as package:
        if package.testzip() is not None:
            raise ValueError(f'Corrupt project: {path}')
        settings = json.loads(package.read('Metadata/project_settings.config'))
        expected_colors = ['#172840', '#A8652D', '#FFCE21', '#F47721'] + (['#BFD985'] if path.parent.name == 'coin' else [])
        if settings.get('filament_colour') != expected_colors:
            raise ValueError(f'{path.name}: unexpected project colors')
        if settings.get('filament_type') != ['PLA'] * len(expected_colors):
            raise ValueError(f'{path.name}: unexpected PLA filament count')
        root = ET.fromstring(package.read('3D/3dmodel.model'))
        config = ET.fromstring(package.read('Metadata/model_settings.config'))
        resources = root.find(NS + 'resources')
        items = {i.get('objectid'): i for i in root.find(NS + 'build')}
        for obj in config.findall('object'):
            assembly = resources.find(f"{NS}object[@id='{obj.get('id')}']")
            build = transform(items[obj.get('id')].get('transform'))
            for part in obj.findall('part'):
                name = part.find("metadata[@key='name']").get('value')
                files = list((ROOT / 'models/stl').rglob(name + '.stl'))
                if len(files) != 1:
                    raise ValueError(f'{name}: expected one matching STL')
                comp = assembly.find(f"{NS}components/{NS}component[@objectid='{part.get('id')}']")
                local = transform(comp.get('transform'))
                doc = ET.fromstring(package.read(comp.get(PROD + 'path').lstrip('/')))
                mesh = doc.find(f"{NS}resources/{NS}object[@id='{part.get('id')}']/{NS}mesh")
                # Translation in XY is plate placement; Z translation can seat a centered part.
                vertices = []
                for vertex in mesh.find(NS + 'vertices'):
                    v = apply(tuple(float(vertex.get(k)) for k in 'xyz'), local)
                    v = apply(v, build)
                    vertices.append((v[0] - build[9], v[1] - build[10], v[2]))
                triangles = Counter(key([vertices[int(t.get(k))] for k in ('v1', 'v2', 'v3')]) for t in mesh.find(NS + 'triangles'))
                if triangles != stl_triangles(files[0]):
                    raise ValueError(f'{path.name}: {name} geometry differs from STL')
                assignment = part.find("metadata[@key='extruder']")
                if assignment is None:
                    assignment = obj.find("metadata[@key='extruder']")
                color_index = int(assignment.get('value'))
                color_name = name.split('_')[-1]
                expected_index = 5 if color_name == 'green' else 2 if color_name == 'brown' else 4 if color_name == 'orange' else 3 if ('yellow' in name) else 1
                if color_index != expected_index:
                    raise ValueError(f'{name}: wrong filament assignment')
                checked += 1
    if not checked:
        raise ValueError(f'No printable parts: {path}')
    print(f'{path.name}: {checked} parts match the STL sources')
    return checked


if __name__ == '__main__':
    for project in sorted((ROOT / 'print').glob('*/*.3mf')):
        check_project(project)
