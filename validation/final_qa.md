# Final print checks

- Coin: both halves load as manifold objects. The H2C project slices with four PLA filaments. The latest project sliced with a 4.0 mm artwork height. The number size and lettering layout are unchanged.
- Mascot: the tab and straight portion of the slot retain 0.15 mm clearance per side. The stand corners are rounded and the slot entrance is beveled. The flush yellow inlay remains clear of the slot. The configured project slices with four PLA filaments.
- Both projects use 0.20 mm layers and an 80 mm/s top-surface setting. The bundled files are projects, not presliced G-code.
- Physical fit, finish, and AMS spool matching have not been tested. Print and dry-fit one set before batching.

- Dual-use coin halves: one Ø15.30 × 2.05 mm pocket per face for Ø15 × 2 mm disc magnets, 3.60 mm rim thickness and 4.00 mm artwork height, and both faces sliced with all four filaments. Magnet pocket upgraded from the prior Ø6.30 fit; not yet physically reprinted with the new discs.

- Latest 15 mm-pocket coin re-sliced successfully in Bambu Studio 02.09.02.65 after normalizing component transforms. Source geometry and pocket dimensions are unchanged. The larger roof bridge remains a physical-print validation item.

- State-event front revision: TEAM #73559 follows a bottom arc at the same radius and font size as the top POTATO DUCKS title. Rim and mascot spacing assertions pass. Both native projects match their STLs; the coin slices with four filaments. The Ø15.30 × 2.05 mm magnet pockets are unchanged. The reverse was subsequently updated for the state event.

- State-event reverse: STATE CHAMPIONSHIP, BIOGLOW, MASON, MI, 2026-27 and FIRST CANOPY plus a simplified leaf/circuit motif. All glyphs appear in the final sliced top-layer toolpaths (nominal estimated per-glyph coverage above 90%). Geometry matches the STL sources and uses four PLA filaments. Physical finish remains untested.

- Season-page refinement: added TEAM #73559 on the reverse and combined 2026-27 FIRST CANOPY in the lower arc. FIRST confirms the biodiversity theme and BIOGLOW challenge. Rebuilt watertight meshes, verified native project/STL agreement, and sliced successfully with four filaments at 0.2 mm. Estimated minimum per-glyph top-layer coverage: team number 97.2%, lower season arc 92.1%. Physical print quality and fit are untested for this revision.

- Unified coin typography: all seven text groups use DejaVu Sans Bold, 4.4 mm nominal font size and 0.07 mm outline expansion. Reverse team and location centers moved +1.00 mm. Minimum reverse feature gap 1.14 mm. Generator mesh checks and native/STL agreement pass; Bambu slice succeeds with four filaments. All text groups have estimated per-glyph top-layer coverage above 95%. Physical print finish remains untested.

- BIOGLOW outline: rounded yellow frame, 0.8 mm wall, 1.0 mm inner text clearance and 0.4 mm raised relief. Spacing assertions pass, including >0.7 mm from the emblem. Exported meshes pass generator watertight/winding/volume checks; native projects match all 19 STL parts. Final Bambu slice succeeds with four filaments; estimated top-layer frame coverage 99.8%, every lettering group above 95%. No physical sample printed for this revision.

- Five-color BIOGLOW revision: light leaf green #BFD985, curved pointed leaf with branching navy veins, curved circuit traces, green banner and navy lettering. Front geometry and 15.30 x 2.05 mm pockets are unchanged. Generator mesh checks pass; native 3MF matches all STL parts and five PLA assignments. Final H2C 0.4 mm/0.2 mm Arachne slice succeeds with all five filaments. Top-layer coverage estimated from G-code paths using actual emitted line widths: green regions minimum 91.8%, leaf veins 99.8%, lettering minima above 95%. This geometric estimate does not predict extrusion quality. No physical test printed.

- Official-resource leaf revision: replaced the hand-drawn emblem with sampled paths 4-11 from the supplied official CMYK PDF. Restores the split leaf, exact circuit curves and four yellow contacts; contacts are enlarged to at least 1.05 mm diameter for printing. One green tile supplies the original negative spaces, avoiding near-coincident overlay slivers. Two original leaf greens map to one filament; fine background pattern omitted. Five-color H2C Arachne slice succeeds; navy detail minimum estimated toolpath coverage 97.3%, yellow contacts/text 95.6%, green regions 91.8%. Mesh and project/STL checks pass. Corrected zero green/yellow purge transitions to 300 mm3; physical purge adequacy and finish need a sample print.
