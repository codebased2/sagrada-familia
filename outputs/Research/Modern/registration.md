# Sagrada Família photographic registration

All Blender UV coordinates use the bottom-left origin, with U increasing to the right and V increasing upwards. Pixel coordinates refer to the auto-oriented photograph at its native resolution with the origin at top-left. Check the orientation field in `provenance.csv` before assigning uncropped original images to UVs.

## Windows

The two source photographs by Triptychon were made five seconds apart in August 2026. They record the blue-green Nativity side and orange-red Passion side, each with two arrays of three lights arranged in three tiers. Each light has a roundel above it, each array has another triangular group of three larger roundels, and the rose has twelve petals. The wave-shaped choir rail partly masks the top of the warm rose.

`glass_corners.csv` registers each central bay of six columns of lights to a rectangle 7.2 pitches wide and 18.2 pitches tall. Each pitch approximates the horizontal spacing between consecutive lights. These are relative proportions. `glass_features.csv` locates the 55 apertures in each bay. L denotes a tall round-headed light, D its small roundel, T a large roundel and R a rose component. L and D identifiers encode level, counted from the bottom, and column, counted from the left. For the rose, these preliminary width and height figures only define a center search area. The refined outlines below supersede them. Numbering starts at the top and proceeds clockwise.

Keep the source texture UVs on a recessed glazing layer. Use the individual aperture centers to locate the glass behind stone mullions and carved reveals. The outer strip, side pillars, floor rail and choir balcony are excluded from the fitted rectangle. No source photograph should be treated as a dimensioned elevation.

## Nativity façade

The supplemental diagram `nativity_landmarks.csv` gives relative proportions digitized from the [Foundation’s Nativity booklet, page 4](https://sagradafamilia.org/documents/20142/1693659/SF_Booklet_06_20260227_digital_AF.pdf/df0f7f01-0ebc-3bae-02a2-2e591e41a2ed#page=4). Its reference rendering is 1620 by 1154 pixels. These points come from a symbolic illustration. They indicate approximate alignment and names only. At the church, viewed head-on from the park, Hope is on the left, Charity is the two-door central group, and Faith is on the right. Two palm columns mark the divisions. The current green doors date to 2014–2015 according to page 6 of the same document. The [first central bronze door](https://www.catalannews.com/life-style/item/first-door-of-the-nativity-facade-of-the-sagrada-familia-has-now-been-fitted) was reported as seven metres tall and three wide.

## Light

`solar.csv` contains directions for an approximate Barcelona solar path over the equinoxes and solstices. The vectors point toward the sun. Negate them for the directions of the light rays. The basis assumes +X toward the northeast Nativity façade and +Y up the nave toward the northwest apse. `solar.py` accepts a registered azimuth if the precise model bearing is known. The lower panes are colored, while upper clerestories transmit largely uncolored textured light. See the [Foundation’s guidance on stained glass and seasonal illumination](https://blog.sagradafamilia.org/en/stained-glass-light-colour-creation/).

## Perspective grids

A single textured face can display a diagonal seam when a strongly oblique photograph is mapped with four UV corners. Each `_grid.csv` file samples the corresponding `_corners.csv` quadrilateral using a projective transform. Build a 12 by 18 grid of faces, with 13 by 19 vertices. Use the local panel coordinates fx and fy between zero and one for geometry and u and v for texture coordinates. The indices ix and iy count from the lower-left corner. A shallow relief pass can move vertices along the surface normal without a change to their projected texture coordinates. Use the same vertex basis for capitals and other projecting parts only where the image depicts them head-on. The camera cannot see the sides hidden in these views.

## Carved openings and urban textures

`portal_notes.csv` identifies placement, obstructions and credit requirements for each extraction. `portal_corners.csv` contains selected areas of the originals for projection, and `portal_grid.csv` gives their perspective grids. The areas are intentionally small because the entrances contain sculptures at multiple depths. An individual region may be useful as a material source or as a visual guide to the carver’s detail. At a moving camera, the spires, columns, sculpture masses and arches need their own geometry, with openings modeled separately. The guides make no claim to a survey.

The close Nativity views were taken from ground level. The dark undersides of the carved canopy belong above the doors. The metallic green entrance leaves and the suspended security hardware in a contemporary view require separate treatment from the early reconstructed masonry. The group above the paired central doors was [installed on 19 March 1958](https://blog.sagradafamilia.org/en/prueba-de-traduccion/). The opening above the same group frames the choir of angels and rose-like lancets. Two dark belfries rise on either side of the slender cypress. The outer belfries are lower than the inner pair.


## Interior material changes

The [Foundation’s interior booklet, page 6](https://sagradafamilia.org/documents/20142/1693659/SF_Booklet_09_20260227_digital_AF.pdf/96d648e4-1172-58bd-fa7b-886ebb516b36#page=6) identifies four different types of stone in the lower columns. The side aisles have Montjuïc sandstone and the main nave granite. The crossing perimeter shifts to basalt, with red porphyry at the four central supports. Facing the apse in image 197452340, the left capital carries a red-rimmed medallion marked Marc, with a winged lion. On the right, a green rim surrounds the winged ox labeled Lluc.

## Aperture shapes and color

For glass geometry, use the refined perimeters in `glass_outlines.csv`. The broader dimensions in `glass_features.csv` only locate the lights. They especially understate the length of the rose petals. Each of the 55 lights per façade has 48 vertices ordered clockwise in the frontal photograph. Close vertex 47 back to vertex 0. The points are registered to the same pitch coordinates as the window grids and include UVs in the original image. Names run from R1 at the top of the rose through R7 below to R12 at the upper left. R0 is the central disk. In a local Blender XZ plane, these loops face positive Y. Reverse their order when viewed from negative Y.

The aperture fit uses a round-headed, elliptical or tapered prior adjusted to the strongest consistent luminous edge. The outer heads of the rose petals are broader than their inner ends. The choir balcony obscures parts of eight upper petals, including much of the warm rose. `behind_balcony` flags inferred vertices. Hide these portions behind the modeled choir in a low-angle view. Their UVs locate the balcony surface in the photograph, so those areas lack reliable glass texture.

`glass_colors.csv` gives the visible fraction of each inset aperture, the proportion of sampled contour positions with clear edge evidence, and color measured across the visible interior. The mean uses inverse sRGB transfer on each pixel before averaging. The hex column re-encodes this mean for display. The near-clip fraction counts pixels reaching 253 or higher on at least one 8-bit channel. Two warm petals have fewer than 100 usable samples and deliberately lack a color. Treat these as photographic color guides. They are sensitive to the camera’s exposure, clipping and white balance and cannot establish optical transmittance.

## Relief studies for Blender

`glass_nativity.obj` and `glass_passion.obj` include 55 openings each. The wall and dark inner rim form a closed shell around each through-opening. Each pane lies on a separate surface behind its reveal. Keep the companion MTL files and the `raw` directory in their relative locations when importing. The OBJ axes are Y up, with the visible face looking toward negative Z. In Blender’s usual OBJ import orientation the pane stands in XZ, viewed from positive Y. Width is 7.24 relative pitches and height is 18.42. Scale as a whole to match the chosen architectural bay.

The shell thickness of 0.282 pitches, the sloping stone returns and the dark metal rim are modeling estimates. The files provide a starting geometry and photographic UVs. The simple MTL materials serve only for registration. For a rendered shot, assign a textured light-transmitting shader to the glazing. The `glass_occluded` material isolates the petals partly hidden in the source. A separate variant can be generated by running `python3 glass_module.py --proxy`. It substitutes a visible opposite petal in each of those positions and assigns `glass_proxy` so the approximations remain identifiable. The original studies retain the measured source view. This script needs NumPy, Shapely 2.1 or newer, and the local registration helpers.

## Envisioned Glory façade

See the frontal relief in 115860586 and the three-quarter view of the 2026 display model in 201452751. The [Foundation’s Glory booklet, pp. 2–4](https://sagradafamilia.org/documents/20142/1693659/SF_Booklet_08_20260227_digital_AF.pdf/5b1ae4de-8917-2c03-b419-9d28450194c7#page=3) describes seven entrances, seven outer narthex columns and another row of eight columns supporting the street halves of the bell towers at about 30 metres. The bell towers from left to right are dedicated to Andrew, Peter, Paul and James the Greater. The Baptistery flanks the entrance on the left, with the Chapel of Penitence and the Sacrament on the right.

`glory_lanterns.csv` traces the two rows of cone-topped hyperboloid lanterns from the booklet’s schematic elevation on page 4. In front are seven, corresponding to the Creation. Behind are nine, associated with choirs of angels. The X coordinate is expressed as a fraction of the distance from the centerline to the outermost rear lantern. The shoulder diameter uses the same horizontal basis. Vertical values express fractions of the distance from the entry podium up to the tallest tip, identified in the text as 80 metres. The central rear lip is hidden. The figures do not establish full-size dimensions or depth, and the project remains subject to design changes.


## City scale and high-angle composition

`eixample_frontages.csv` describes seven residential frontages across Plaça de la Sagrada Família, facing the Passion façade. Their frontages run left to right from one chamfer to the next in 158276432. The CC0 view 61900330 shows the upper stories and roofs of the same block in 2015. Each bay center is normalized within its own frontage. The upper-level counts are estimates from visible windows and exclude the street floor and set-back roof additions.

The nominal Eixample grid has approximately [113-metre chamfered blocks](https://www.cccb.org/en/w/exhibitions/cerda-and-the-barcelona-of-the-future) with [20-metre streets](https://eixample.epbcn.com/geometria/). `camera_match.py` approximates the composition of 110515111, taken from above the Passion side in July 2020. It uses candidate street crossings, tower axes and crane masts in a perspective projection. A representative framing looks down about 38 degrees toward a ground point 25 metres beyond the center toward Passion and 7 metres toward the apse. The optical axis points approximately 27 degrees from +X toward +Y. The portrait field of view is roughly 39 degrees vertically. This is a loose framing guide. Ground-control residuals reach about 28 pixels in a 1740-pixel-tall reference view at the nearest four intersections. The image may be cropped, and the surrounding street slopes and widths vary.
