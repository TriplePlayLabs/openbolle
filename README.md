<picture>
  <source media="(prefers-color-scheme: dark)" srcset="design/openbolle_logo_donker.png">
  <img src="design/openbolle_logo_licht.png" width="320" alt="openBolle">
</picture>

# A small companion for your dashboard

Bolle started with a simple idea. Could a round screen give you directions, show your speed and answer a question while your phone stays in your pocket? Its face has two eyes. Its printed case holds the screen, GPS, speaker and battery.

## What Bolle does

![Your phone connects to Bolle over Bluetooth. Bolle shows GPS speed and runs accessory apps. Wi-Fi connects it to voice services, server apps and updates.](design/hoe-bolle-werkt.svg)

Without Wi-Fi, Bolle shows your speed and the limit from its built-in map, and warns for speed cameras, average-speed checks and red-light cameras. Paired with your iPhone it shows music, calls and messages. It also suggests a break after two hours of driving, reminds you to check the back seat, warns when a low sun is straight ahead and gives each trip an eco score. To switch apps without your voice, swipe up from the bottom edge. When nothing needs your attention, Bolle just looks at you with two eyes, and a small pet that looks like the O in the logo grows with every kilometre you drive.

With Wi-Fi it adds route planning, traffic jams and matrix signs, low-emission and zero-emission zones, bridge openings, closures and events for the day, a departure tip, the nearest fast chargers with free points or fuel stations that are open (one tap starts navigation), a free charger as backup when yours gets taken, air quality, the weather and your car's MOT date. Ask "Hey Bolle" a question, including "are we there yet?". Updates install by themselves while you are parked. The status screen shows how strong the Wi-Fi signal is, and if an app for your car reports the car's own speed, Bolle can use that when GPS has no reception.

## Where it stands

The current version is BolleOS 1.0.21. Updates arrive over Wi-Fi and Bolle accepts only signed ones. Recent changes:

- **Simpler controls.** Double-tap the home screen for a menu of four choices. Swipe right to go back. The clock and the pet share one screen, and every alert has the same layout. The pet asks for what it needs, and one button below it does that.
- **No key to enter.** A new Bolle registers itself with the platform once it has Wi-Fi.
- **Traffic sharing, if you say yes.** Bolle asks once whether it may share anonymously how traffic moves. Each trip gets a random number, and the first and last 500 metres are never sent. The platform detects traffic jams from the shared trips and shows them on a [live dashboard](https://openbolle.nl/dashboard), next to open data such as NDW traffic, bridges, air quality and fast chargers.
- **Low battery or tank.** An app for a car brand can tell Bolle how full the battery or tank is, and the car's own speed. Every brand uses [the same format](https://openbolle.nl/docs/ontwikkelen/naslag/voertuig). When the level runs low, Bolle shows the nearest charger or station by itself. The Tesla app is the first to do this.

## Build your own

Start with the [build guide](https://openbolle.nl/docs/bolle). It lists the parts and explains how to put them together. The case print files and the full parts list, including the screws, are in [models/case/v1/](models/case/v1/), which also explains how to print them. The same files are attached to each [release](https://github.com/jolynstudios/openbolle/releases). Then connect Bolle by USB and open the [installer](https://openbolle.nl/installeren). The site and device menus are in Dutch.

For the car, print a mount from [models/mounts/](models/mounts/), sorted by car brand. There is one for the [Tesla Model 3 and Model Y dashboard](models/mounts/tesla/model-3-y-dashboard/) and a [universal carrier with coupling](models/mounts/universal/carrier-with-coupling/) for any flat dashboard.

## How it works

The architecture is described (in Dutch) under [How it works](https://openbolle.nl/docs/hoe-het-werkt): the openBolle phone app, Bolle itself, the openBolle server and how they talk to each other, plus security and the API.

openBolle runs on open data, such as OpenStreetMap, NDW traffic data, PDOK addresses, RDW vehicle data and CBS statistics. The openBolle server fetches these sources and caches them, so the app and Bolle get their data from openbolle.nl; the few exceptions (such as the map tiles in the app) are listed too. The [sources page](https://openbolle.nl/docs/hoe-het-werkt/bronnen) lists every source, its licence and the required attribution.

## Explore the project

The [design folder](design/) holds the artwork. For setup, operation and the software behind Bolle, visit [openbolle.nl](https://openbolle.nl/). To build an app, follow the [development guide](https://openbolle.nl/docs/ontwikkelen/) or open the [English tools and examples](https://github.com/jolynstudios/openbolle-apps).

The case and the mounts in [models/](models/) use CC BY-SA 4.0. BolleOS is distributed as a signed download for use on your own device. Its source is private. Apps and the SDK have their own licences.
