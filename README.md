<picture>
  <source media="(prefers-color-scheme: dark)" srcset="design/openbolle_logo_donker.png">
  <img src="design/openbolle_logo_licht.png" width="320" alt="openBolle">
</picture>

# openBolle

**Help build an open platform.** Make an app, improve the case, fix a speed limit in OpenStreetMap or [share an idea](https://github.com/TriplePlayLabs/openbolle/issues).

openBolle is a driving companion built on open data. The **openBolle app** on your phone is the heart of it. The **openBolle device**, a small round screen for the dashboard that you build yourself, is the companion next to the app. The app works fine without the device.

The app, the site and the device menus are in Dutch.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="design/what-openbolle-does-dark.png">
  <img src="design/what-openbolle-does-light.png" width="560" alt="What openBolle does. The openBolle app on iPhone and Android has the map, navigation, traffic and speed cameras, fuel and chargers nearby, and apps from the store. Over Bluetooth it gives the openBolle device the route, internet, messages and music. The device shows speed, the limit and fixed cameras from its own map without internet, has two eyes that react to your driving and a pet that grows up while you drive. Over Wi-Fi or the phone it only talks to the openBolle server: traffic from open data, apps from the store, anonymous traffic sharing only if you say yes, and signed updates. On iPhone messages and music go straight to the device, on Android through the app. Voice comes later.">
</picture>

## Why it is different

- **The screen does not hold on to you.** While you drive, the device shows your speed and the limit, one thing at a time and at most one line of text. A warning stays for three seconds and is gone. The eyes react to braking, speeding and corners.
- **Calm driving is a game, and the game never becomes a report.** Every calm kilometre makes the pet grow and earns a star; hard braking, hard acceleration and speeding count for half and cost it health. Your trips stay on your phone. There is no account, sharing is off until you say yes, and nothing about you goes to anyone else.
- **Made for the Dutch road.** The limit and the hectometre posts are on board the device. Fixed cameras and average-speed checks can each be switched off. Open bridges and traffic from the NDW are part of it. On a motorcycle the queue time assumes you filter, at most 10 km/h faster than the queue. On a bike the device drops cameras and the limit.
- **It is yours.** Home, work and recent destinations stay on your phone. The phone follows the route itself; the server answers the route request and does not keep it. You print the case yourself, the device is never locked down, and it also works without the app.

For a bakery that is open right now, or a trip abroad, an ordinary map app is still the better tool. openBolle is for the drive itself: the limit, hazards, the next turn, and a pet that likes it when you take it easy.

## The openBolle app

The app is for iPhone and Android. It is in testing and not in the app stores yet.

- **Navigation** with its own map and turn-by-turn directions, for a car, a motorcycle or a bike.
- **Traffic and speed cameras** from open data: traffic jams, incidents, the speed limit and fixed cameras.
- **Nearby** fuel stations and fast chargers, and the weather. Fuel shows the average CBS price, with the motorway surcharge where it applies. For an electric car the route plans charging stops from the live NDW open data, adjusts to how your car actually uses energy, and finds another charger if one fills up on the way.
- **openBolle, the pet.** It hatches from an egg and grows up as you drive. Calm driving does it good.
- **Apps** such as Homey and Tesla, from the openBolle store or a store you add yourself.
- **A leaderboard**, only if you join.
- **Traffic sharing**, only if you say yes. Each trip gets a random number and the first and last 500 metres are never sent. Counts are only kept from 5 different devices. Nothing about you or your trips goes to anyone else; only anonymous counts per stretch of road can. Our promises are in one place: [Wat we beloven](https://openbolle.nl/docs/hoe-het-werkt/gegevens/waarom#wat-we-beloven). [Wat we verzamelen](https://openbolle.nl/docs/hoe-het-werkt/wat-we-verzamelen) lists exactly what is collected, how long it is kept and who never gets it.

Read more in [how it works](https://openbolle.nl/docs/hoe-het-werkt).

## The openBolle device

The openBolle device is a round screen in a printed case, with GPS, a speaker and a battery. It runs BolleOS.

- **Next to the app:** the phone's navigation shows on the device (arrow, distance, lanes), the device uses the phone's internet over Bluetooth, on Android the app passes on music, calls and messages, and the pet is saved in the app. Sensitive steps need a tap on the device itself.
- **On its own:** the device keeps working without the app. It shows your speed, the limit and the hectometre posts from its built-in map, warns for fixed speed cameras, navigates over Wi-Fi or a hotspot, and shows music, calls and messages from your iPhone. When nothing needs your attention, it looks at you with two eyes.

Read more in the [openBolle device guide](https://openbolle.nl/docs/bolle).

## What is open

- **Free where it matters.** The core of openBolle is free, and what keeps you driving safely (speed cameras, the limit, hazards, navigation) stays free.
- **Open data.** openBolle runs on open sources that allow commercial use, such as OpenStreetMap, NDW traffic data and PDOK addresses. The openBolle server fetches and caches them, so the app and the device talk to openbolle.nl only. The few exceptions (such as the map tiles in the app) are listed too. The [sources page](https://openbolle.nl/docs/hoe-het-werkt/bronnen) names every source, its licence and the required attribution.
- **An open device.** The openBolle device is never locked down. You build it yourself and you can always flash your own software over USB.
- **Signed updates.** BolleOS only accepts over-the-air updates signed by openBolle. The signed bundles are attached to each [release](https://github.com/TriplePlayLabs/openbolle/releases).
- **Open apps.** Anyone can build an app or run a store. An app runs in the phone app and on the round screen. The tools, the SDK and the examples are in [openbolle-apps](https://github.com/TriplePlayLabs/openbolle-apps).
- **An open view of the traffic.** The [live dashboard](https://openbolle.nl/dashboard) shows the combined, anonymous traffic picture next to the open data.

The source of BolleOS and of the app is private. BolleOS is distributed as a signed download for use on your own device.

## Build your own openBolle

Start with the [build guide](https://openbolle.nl/docs/bolle). It lists the parts and explains how to put them together. The case print files are in [models/case/](models/case/): always the newest design, with the full parts list, the screws and how to print them. Then connect the device by USB and open the [installer](https://openbolle.nl/installeren) in Chrome or Edge.

For the car, print a mount from [models/mounts/](models/mounts/), sorted by car brand. There is one for the [Tesla Model 3 and Model Y dashboard](models/mounts/tesla/model-3-y-dashboard/) and a [universal carrier with coupling](models/mounts/universal/carrier-with-coupling/) for any flat dashboard.

## Documentation

All documentation is on [openbolle.nl](https://openbolle.nl/) (in Dutch):

- [The openBolle device: build, install and use](https://openbolle.nl/docs/bolle)
- [How it works](https://openbolle.nl/docs/hoe-het-werkt): the app, the device, the server and how they talk to each other, plus security and the API
- [Build an app](https://openbolle.nl/docs/ontwikkelen), with [English tools and examples](https://github.com/TriplePlayLabs/openbolle-apps)
- [Wat we verzamelen](https://openbolle.nl/docs/hoe-het-werkt/wat-we-verzamelen): what is collected and what is not
- [Live traffic dashboard](https://openbolle.nl/dashboard)

## Licences

The case and the mounts in [models/](models/) use CC BY-SA 4.0. The [design folder](design/) holds the artwork; `design/make_diagram.py` redraws the overview picture. Apps and the SDK have their own licences.

openBolle is made by [TriplePlay Labs](https://github.com/TriplePlayLabs).
