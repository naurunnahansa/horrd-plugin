# Use a free broadcast camera and softbox in Blender

The [broadcast camera](https://horrd.com/asset/universal-city-h064-broadcast-camera-cc0) and [studio softbox](https://horrd.com/asset/universal-city-h065-studio-softbox-cc0) import as props. Together the two CC0 GLBs take 7,433,260 bytes. To shoot through the lens or illuminate a subject, add the corresponding Blender objects.

## Put the viewpoint just outside the lens

Start with an empty scene in metres and import the broadcast camera GLB at its original scale and position. Add a camera. In the Transform panel, enter the following **world coordinates**.

| Object | X | Y | Z | XYZ Euler rotation |
| --- | ---: | ---: | ---: | --- |
| Camera | 0 m | −0.640 m | 1.260 m | 90°, 0°, 180° |
| Area light for a separate softbox test | 0 m | −0.840 m | 1.497 m | 90°, 0°, 180° |

Set the new camera as the active scene camera. Aim down the negative Y axis with Z up. Place a subject near (0, −3, 1.260) m and switch to camera view. The lens housing should be behind you. Choose a focal length for your framing.

## Make the softbox emit light

Try the softbox in a separate empty scene. Import the GLB, add an area light using the second row and set its shape to Disk with a diameter of 1 m. The diffuser is about 1.157 m across. Set power to suit your scene and exposure.

To combine the setups, move the softbox and its light together to one side of the camera. Parent the light to the imported rig using Keep Transform before moving it. Do the same for the camera and its prop. The coordinates above apply only to the untouched imports.

## How we checked placement

In Blender 5.3.1 we cast a ray along positive Y from each position. The camera ray hit the optical stack at Y = −0.4875 m. The light ray hit the diffusion silk at about Y = −0.7913 m. In each isolated scene the forward ray was clear. These starting positions are specific to the meshes. They do not simulate calibrated optics.

## Which studio props contain cameras or lights?

We checked the glTF camera and punctual light definitions, then imported each file into an empty Blender scene and counted mesh, camera and light objects. Every file below had zero camera and zero light objects. An emissive material can still affect a render.

| CC0 model | GLB bytes | Blender mesh objects |
| --- | ---: | ---: |
| [Backdrop roller](https://horrd.com/asset/universal-city-h068-backdrop-roller-cc0) | 8,265,156 | 11 |
| [Broadcast camera](https://horrd.com/asset/universal-city-h064-broadcast-camera-cc0) | 3,182,336 | 20 |
| [C-stand](https://horrd.com/asset/universal-city-h066-c-stand-cc0) | 2,113,076 | 14 |
| [Camera tripod](https://horrd.com/asset/universal-home-999-collection40-cc0) | 10,216,332 | 250 |
| [Cinema projector](https://horrd.com/asset/universal-city-h070-cinema-projector-cc0) | 8,358,744 | 17 |
| [Compact mirrorless camera](https://horrd.com/asset/universal-home-114-electronics-cc0) | 8,432,208 | 81 |
| [Moving head light](https://horrd.com/asset/universal-city-h049-moving-head-light-cc0) | 2,615,764 | 4 |
| [Security camera](https://horrd.com/asset/universal-home-689-collection25-cc0) | 3,428,900 | 22 |
| [Studio boom arm](https://horrd.com/asset/universal-home-648-collection23-cc0) | 4,792,768 | 140 |
| [Studio softbox](https://horrd.com/asset/universal-city-h065-studio-softbox-cc0) | 4,250,924 | 8 |
| [USB microphone](https://horrd.com/asset/universal-home-647-collection23-cc0) | 9,030,532 | 147 |
| [Umbrella reflector](https://horrd.com/asset/universal-city-h067-umbrella-reflector-cc0) | 4,913,004 | 15 |

[File hashes and measurements](studio-props.json) · [Browse stage equipment on Horrd](https://horrd.com/models/events/) · [Compare fixtures that import with lights](lighting.md)

Horrd uses AI-assisted modeling. The models are CC0 and credit is optional. Check the [daily download allowance](https://horrd.com/v1/quota) before fetching multiple files.
