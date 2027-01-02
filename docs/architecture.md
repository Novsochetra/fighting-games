# Architecture

A small retro arcade: a Node server, the arcade itself (a React app with its home, leaderboard,
supporters and credits screens), and one folder per game. The arcade is TypeScript and React, built
by Vite; its logic stays in plain modules (`.js`, tested on their own), which the components call.
`CLAUDE.md` ("Layout of the arcade") says which of its folders each part goes in. The games are
their own apps of native ES modules, written and run in development as they are, which the build
only joins into a few bundles per game (see The build).

```
apps/
  server/                 Node HTTP server: the API (games, supporters, health) and the arcade's files
    src/
      db/                 the Postgres pool, the migrations and their runner (migrate-cli.js)
      routes/             the API's routes, and app-files.js: the build, Vite as you write (dev), or
                          the arcade as written with no Vite (the tests' server)
      security/           the same-site check and the rate limit for the API
      storage/            files in S3, sent from CloudFront (see File storage): the runs' posters
      supporters/         reading a gift, the Postgres and in-memory stores, the JSON they send
      paths.js            where each part lies on disk: the arcade, its pages, public/ and src/, the
                          games and the packages
      as-is-files.js      what the arcade sends as it is, past Vite (the games, the art, robots.txt…),
                          and where each lives on disk (sourceOfAsIs)
      build-version.js    the version each build of the arcade carries (see A new build)
    test/{unit,integration}
  live/                   the live service, a second Railway service: parties (a code shared among
                          friends, up to 8) and voice tickets for LiveKit, for any game in its list
                          (see Live service); it reuses the server's rate limit and responses
    src/
      parties/            the party book in memory: codes, checks, members
      voice/              tickets and LiveKit rooms
      pads/, arena/       the WebSocket relays: phones as a game's pad, and online matches
      sockets/            what the two share: their paths on one server, refusals, the heartbeat
      http/, routes/      the answer to each request, CORS for the games' own sites, the routes
    test/{unit,integration}
  web/                    everything the browser loads: the arcade, the games and the packages
    arcade/               the arcade, one React app of five screens (see One app)
      pages/              its five pages, Vite's root: index.html, and leaderboard/, supporters/,
                          credits/ and wallpapers/ each with its own index.html
      public/             sent as it is at the root of the arcade's address, with appearance-early.js,
                          the classic script that sets light or dark before the first paint
        assets/           the arcade's icons, launch screens and manifest (tools/arcade_icons.py and
                          arcade_splash.py draw them),
                          donate/khqr.jpg, the KHQR code the donate sheet shows,
                          social/entry-screen.jpg, the picture a shared link shows, and
                          credits/, the maker's photos the credits screen shows
        robots.txt        lets every crawler in and names the sitemap
        sitemap.xml       every page this server sends (see Search and link previews)
      src/                the app, @/ in its imports; a page loads it as /src/main.tsx
        main.tsx          the app every page starts, on the screen the page names (App.tsx beside it)
        screens/          one folder per screen (home/, leaderboard/, supporters/, credits/,
                          wallpapers/), a folder
                          per feature inside (home/carousel/, supporters/donate/), and
                          render-screen.tsx, the one file outside them that loads a screen
        components/       the UI parts two or more screens show: page-bar/, sheet/, notice/,
                          segmented/, layout-swap/, board/, avatar/ and icons.tsx
        api/              every request, its reader and the hook that loads it: catalog/,
                          leaderboard/, supporters/, and offline/, which asks the worker
        services/         what is made once per page and reached with useArcade()
                          (arcade-context.tsx): preferences, appearance, sound, analytics, install,
                          updates, and what they take from the browser (browser-ports.ts)
        navigation/       routes/ (SCREENS, SCREEN_HEADS, board-route.js), stack/ (the screen stack
                          and its slides) and back/ (Back to the arcade)
        hooks/            hooks that know no feature
        utils/            plain helpers that know no feature (dom.js, format.js, aria.js…)
        styles/           what every screen stands on: tokens.css holds the colors, type and motion
                          of every screen, with page.css, buttons.css and scroll-edge.css
        service-worker/   the service worker, which keeps the arcade and each game played for offline
      test/{unit,integration,regression,support}
                          the arcade's tests, mirroring src/ (support/render-arcade.tsx renders it)
      build-steps/        the build's own steps: bundle-game.js joins each game's scripts into bundles
      vite.config.ts      the build: the five pages into dist/, the as-is files copied beside them
    packages/
      <name>/             code more than one game uses (input: the gamepad, keys, rumble;
                          touch-pad: the touch controls drawn from a skin; screen: the stage fit,
                          folds, notches, gesture guards, full screen, the frame loop; audio: Web
                          Audio opened and unlocked; host: the way back to the arcade, JSON kept in
                          storage, the live service's address; phone-pad: a phone as a game's pad;
                          qr-scan: a QR code read with the camera; map: a layer of tiles laid on a
                          grid), which knows no game;
                          src/ and test/{unit,integration}, joined into each game
    games/
      <game-id>/          one self-contained app: it loads nothing from outside its folder but the
                          packages, which the build joins into its own bundles
        game.json         catalog entry, read by the server
        index.html        the game page
        assets/           sprites, icons, manifest
        styles/           the game page CSS; tokens.css holds the game's own design tokens
        src/              game modules
        dev/              pages to work on the game with (Naga Eleven's camera lab), each bundled
                          beside itself (bundle-game.js), never in the game's offline download
        test/{unit,integration,regression,support}
    package.json          the arcade's packages from npm (React, React Router, TanStack Query, Vite…)
.railway/railway.ts       the Railway service's settings (docs/deploy-railway.md)
tools/eslint-rules/       the project's own lint rules
tools/claude-hooks/       the Claude Code hooks: each comment Claude adds, and the commit gate
tools/kit-luy-key-art/    paints គិតលុយ's banner and poster from the game's own styles and figures
docs/                     this file, deploy-railway.md and boss-kits.md
```

Below, a path that starts with `arcade/` is named from `apps/web/`, as `games/<id>/` and
`packages/<name>/` are, and one that starts with a folder of the arcade's `src/` (`api/`,
`components/`, `services/`, `screens/`…) from `arcade/src/`; a game's own files are named from its
folder, and the server's from its own.

## Independent games

The arcade and every game are separate apps that share no file. Each has its own design tokens
(`arcade/src/styles/tokens.css`, `games/<id>/styles/tokens.css`), styles and modules, so a game can
change its look without touching the arcade or another game. The arcade knows a game only through
its `game.json` and the art it names (`cover`, `banner`, `poster`, `screenshot`) and its trailer
(`trailer`, see Home page); a game links back to the arcade only by address (`../../`).
`arcade/test/integration/independence.test.js` fails if a game loads a file from outside its folder
or the packages, a package loads a file from outside the packages, or the arcade (any of its pages,
modules or public files) loads a file from a game.

A game hosted on its own site, such as Morodok Angkor (`games/morodok-angkor/`, at
`https://morodokangkor.com/`), keeps only its `game.json` and art here. Its `url` must be an `https:`
address (checked by the server, `game-entry.js`, and again by the arcade, `view-models.js`), and
Play opens it there instead of `games/<id>/`. The arcade draws art pixelated, block by block; a game
whose art is rendered, like a 3D world, sets `"pixelArt": false` and its card, tile, backdrop and
details art stay smooth (`is-smooth`).

## Shared packages

What more than one game needs and no game should write again, such as reading a gamepad, lives in
`packages/<name>/`, plain ES modules with their own tests (`packages/input/` holds the standard pad,
its dead zones and menu repeat, pressing and letting go of an action, and a pad's rumble and a
phone's buzz). A package knows no game: the game passes in what is its own (its actions, which keys
and buttons give them, its haptic cues), and a package that draws reads the game's tokens, with no
colors of its own. A game imports a package by its path (`../../../../packages/input/src/gamepad.js`),
so nothing is installed and the browser, Vite and the tests all find it the same way.

Sharing stops at the build: `npm run dev` serves `packages/` as it is written (`DEV_ONLY_AS_IS` in
`as-is-files.js`), and the build joins what a game imports into that game's own bundles and copies
no package into `dist/`. A game shipped, or saved for offline, still loads nothing from outside its
folder. A change to a package reaches every game that uses it on the next build, so every game's
tests run with the package's own (`npm run check`).

### Screen

`packages/screen/` fits a game to the screen it is played on. `stage-fit.js` (`arrangeView`)
letterboxes the game's view in its own shape, and stands it over the touch controls on an upright
phone, or on a screen held sideways when that costs the stage at most a fifth of its width (an
unfolded foldable, not a tablet); it works the shape out in its smallest terms (768x432 is 16 to 9),
so every layout comes out to the pixel as it did before the package, checked over 1.4 million
screens. `viewport-segments.js` reads a half-folded phone's halves (`readHinge`, `onFoldChange`),
`safe-area.js` the notch and home bar insets, `gesture-guards.js` cancels iPhone Safari's pinch and
double-tap zoom, long-press callouts and selection, and `fullscreen.js` goes full screen and locks a
phone to landscape where the browser allows. `frame-loop.js` (`startLoop`) steps a game once a
frame with the time since the last, cut to the `longestFrameMs` the game passes. A skin's `frame`
(`arrangeView`, `framed`) keeps the stage inside it, clear of the controls beside or under it, unless
a fold or the touch controls being off says otherwise. Steel & Dust passes its 768x432 view and its controls' height
(`src/ui/screen/stage-layout.js`), and keeps where the stick rests, the menus' box on a fold and
the pause plaque, which are its own.

### Host

`packages/host/` is what a game needs from the page it runs on. `arcade-exit.js`
(`createArcadeExit`) is a game's way back to the arcade: one step back in the tab's history when
the arcade opened the game, so the arcade comes back as it was left, else the arcade's address
(`../../`). `json-storage.js` (`readJson`, `writeJson`) reads and writes JSON in a storage that may
be missing, blocked or hold bad data, giving a fallback instead of throwing. Steel & Dust and
គិតលុយ both use them; each keeps its own keys and its own checks of what it reads back.
`live-url.js` (`liveUrlFor`) is where a page finds the live service: the production address the
game passes, or port 8766 of the computer serving a page over plain http.

### Audio

`packages/audio/` is what a game needs before it can make a sound with Web Audio. `open-context.js`
(`openContext`) makes the context, has an iPhone play it through the silent switch and hands it to
the game, which builds its own graph on it; it gives `null` where there is no Web Audio or the
browser refuses, and the game goes on in silence. `noise-buffer.js` (`noiseBuffer`) is a stretch of
noise of the length the game asks for. `install-unlock.js` (`installAudioUnlock`) unlocks the sound
on a tap, click or key, as phones ask, and rests it while the page is hidden. Garuda Skies and
គិតលុយ use them.

### Howler

`packages/howler/` is howler.js 2.2.4, which plays sound files, for the games that have recorded songs
(Steel & Dust 2 and The Universe). It ships only as a script that leaves its names on the page, which
a browser cannot import, so `src/vendor/howler.js` is its core build with the exports of an ES module
round it, and its licence beside it.

### Recorded runs

`packages/recording/` is what a game's tests need to record a run and play it again.
`portable-math.js` (`withPortableMath`) rounds what Apple's arm64 and x64 round differently, so a run
recorded on one is the same on the other (Garuda Skies' matches, The Universe's histories).

### Touch pad and skins

`packages/touch-pad/` draws a game's touch controls from a skin and answers the thumbs on them, as
Delta's controller skins do. A skin is data the game ships (Steel & Dust's are in
`src/data/skins/`), never code, and players cannot bring their own. It has an `id`, a `name` and a
layout for each way the phone is held (`landscape`, `portrait`), each listing its controls:

- `kind`: `button`, `dpad` or `stick` (one at most), and an `id` unique in the layout, by which a
  player's own layout and the game's states (`ready`, `empty`) name it;
- `inputs`, what it gives the game: a list for a button, which presses them all at once (a combo),
  or the input each of `up`, `right`, `down` and `left` holds for a stick or a d-pad;
- optionally a `label`, its `class` names (the game's styles paint it), a `size` (px at the game's
  scale 1; without it a stick is 128 and the rest 64), an `aspect` (its height over its width, for
  a pill: only for what runs the game, or a player's pick for a key the skin offers one for, as
  Steel & Dust's skin tests hold) and `at`: its centre as fractions of the safe area, moved by `dx` and `dy` px at the
  game's scale 1, so a cluster anchored to a corner keeps its shape from a small phone to a tablet
  and clears a notch (a stick stands by `x` and `y` alone). A layout places all its controls or
  none; one that places none, like Steel & Dust's `classic`, leaves them to the game's own styles.

A layout may also wrap the game in a `shell` (its `class` names), a handheld's case drawn behind
the stage with a bezel round its screen, and keep the game's screen inside a `screen` frame: px at
the game's scale 1 from each side of the safe area, the screen at the top of what is left or in
its middle (`align`). `renderShell(layer, layout)` draws it in a layer the game gives it behind its
stage, `placeShell(layer, rect)` puts the bezel round the stage, and the shell is cut open there
(a mask), so what lies under it shows through even where a copy of it lies over everything.

`renderPad(layer, layout)` draws a layout first in the touch layer, in a `.pad`: the stick in a
`.pad-zone` of its own, the rest in `.pad-controls` after it, each with its `data-control`. The
same layout again is left as it is, so a refit never cuts a press short, and each pad keeps its
controls by id, as a game asks for one on every frame (`control(id)`, for states like ULT ready). `placePad(layer, places)`
stands each control by its centre (`--pad-x`, `--pad-y`, `--pad-dx`, `--pad-dy`) and size
(`--pad-size`): the player's own places first, where they put them on the screen, else the skin's
(`placesOf`), inside the safe area (`.pad-safe`, from `--pad-safe-*` where the game sets them, as
on a folded phone's half, else the browser's insets). `installTouchPad(layer, options)` answers on the
layer for whatever is drawn on it: a button calls `handler.press` and `handler.release` for each
of its inputs, and the stick and the d-pad (three by three, a corner holding two directions,
`dpad-math.js`) call `handler.steer(input, on)` as a thumb moves on them. Each press flips the
button's `data-pulse` between `a` and `b`, so a skin can play an animation of its own afresh on every
press, even one a quick tap or the next press cuts short; the pad lets the pulse go once it has
played or was cut off (`animationend`, `animationcancel`), as an animation plays again when the
touch layer comes back into view, and a resumed game would pop every button pressed before. The pad's own rules
(`pad-styles.js`, put first in the head) stand and size the controls from the game's
`--pad-scale`, and never paint them. A control's offsets from its corner grow with that scale as
much as its size does, and the screen between the corners does not, so controls anchored to
opposite edges close in on each other as it grows: `roomyScale` (`pad-room.js`) finds the largest
scale, up to the one a player wants, at which a skin's own places keep every control, in each shape
it may take, a gap from the others, whole on the layer and clear of what the game keeps out (a
shell's bezel round its screen). A game's tests check each skin it ships (`skinProblems`,
`skin-check.js`), and `renderPad(layer, layout, { debug: true })` outlines every control and zone.

### QR scan

`packages/qr-scan/` reads a QR code with the phone's camera inside the game, as the camera app would
open its link in the browser, out of a game added to the home screen. `openQrScan` opens the back
camera over the page (`scan-view.js`: the camera, a square to aim with, a line of help and Cancel, in
the game's words and painted by its styles through the `qr-scan-*` classes) and reads about seven
frames a second (`scan-loop.js`) until the game's `accept` takes what one holds; it then closes,
lets go of the camera and hands over what was taken. A scan closed any other way says why
(`cancelled`, `blocked`, `no-camera`, `failed`), and one closed while the camera starts lets go of
it the moment it comes. `canOpenCamera(navigator)` says whether to offer it at all.

Chrome on Android reads the frames with its own `BarcodeDetector`; Safari has none, so it gets
jsQR, imported only once a scan starts. jsQR ships only as a UMD bundle, which a browser cannot
import, so `tools/vendor/vendor-jsqr.js` writes it into `src/vendor/` as an ES module from the
`jsqr` dev dependency, with its licence; lint and Prettier leave `src/vendor/` alone, and a test
holds the copy to the installed package. After `npm install` changes jsQR, run the tool again.

Steel & Dust offers **Scan QR code** first in its Join a game panel on a phone with a camera
(`src/ui/phone/phone-scan.js`). It takes only the room's code from a link to its own page
(`codeOfScan` in `src/pad/room-code.js`), so another game's QR code or any other leaves the phone
where it is, and joins the room as a typed code does. Going back from the panel turns the camera off.

### Phone pad

`packages/phone-pad/` makes a phone a game's pad, through the live service (see Live service).
The game opens a room (`createPhoneHost`, its `open` when the player asks), shows its QR code and
code (`renderPairView`, in the game's words, painted by its styles) and reads every phone as a
standard gamepad: `withPhonePads(navigator, pads)` adds them after its real pads, so the game's own
gamepad reader plays them, with no code of its own for phones. The QR code opens the game itself
with the room's code (`?code=`), and the game on the phone is the pad (`startPhonePad`): its pad
mode, below. A phone presses buttons of the standard pad by name (`a`, `b`, `x`, `y`, `start`,
`up`… in `buttons.js`), so the game gives the moves their buttons as it does for a gamepad.

- **Two ways in:** each phone sends what it holds, one bit per button, over the relay at first. It
  then offers the game a direct WebRTC link with no STUN or TURN server, so only a phone on the
  same network as the game links directly (a few ms instead of a trip to Singapore and back), and
  nothing goes to anyone else's server. The phone moves to the link once it opens and back to the
  relay if it closes; a message counts up, so the game takes only a newer one.
- **No lost taps:** a direct link drops a late message rather than wait, so the phone sends what it
  holds again every 100 ms while it is open; a press let go before the game's next read still reads
  as down once (`createPhonePads`).
- **Lag:** twice a second the game sends each phone on a direct link a ping with its own clock,
  which the phone sends straight back; half the trip of the last ten (`createLagMeter`, `lag.js`)
  shows by the phone in the game's Connect a phone panel, as the usual and the worst ("4 ms, up to
  31 ms"). The relay passes no ping, so a phone on it shows no lag. The panel puts in only the list
  of phones again as they change, as a QR code put in again would flicker.
- **Players:** a game for more than one player may seat a phone as it joins (`onJoin`), hears the
  player a phone asks to be (`onSeat`) and says which one each phone is (`seatOf`, 0 for none), told
  to a phone as it joins and to all of them on `tellSeats`. The phone shows its pick at once and
  then what the game says. Both go over the relay.
- **Put away:** a phone hidden lets go of everything, so the game never sees a button stuck down,
  and it asks the screen to stay lit while it is the pad.
- **Addresses:** the game names its page and the live service's address on Railway; a page on
  plain http is the dev server, whose live service is the Mac's own (`liveUrlFor`,
  `packages/host`, port 8766). Off Railway the live service puts the Mac's Wi-Fi address in a pad
  link in place of `localhost` (`src/pads/lan-address.js`), which on a phone would be the phone.
- **Home screen:** on Android, Chrome opens a scanned link in the game or the arcade on the home
  screen, as the link lies in its scope (`launch_handler` in each manifest takes it into one already
  open). iPhone always opens it in Safari, so the game's Join a game panel scans the QR
  code itself (`packages/qr-scan/`, below) or asks for the code, and the player stays in the game
  they opened.

A new game adds `withPhonePads` round the navigator its gamepad reader reads, a panel that shows
`renderPairView`, and a pad mode: on `?code=`, its touch controls press a phone pad's buttons.

**Steel & Dust's pad mode** (`src/pad/`): `startPadMode` joins the room and puts the game in the
`pad` mode, in which no fight runs and the stage, which a handheld skin frames as its screen, says
how the pad is linked. Every skin and layout of the Skins screen is the pad's, saved in the same
settings as for play on that phone; the moves press A (JUMP), B (DASH), X (ATTACK), Y (HEAVY) and RB
(ULT), the stick or d-pad the d-pad, and START stands on the stage under its status, for every skin
(II is hidden there). A phone with no seat shows **Pick your player** (`padSeat`): Player 1 or
Player 2, when it joins with no box open on Who plays?, when its seat goes to someone else, or from
Change player in its menu. In the game's menus a pad's START picks what is highlighted, as A does;
the pause menu opens on Resume, so START twice pauses and resumes. Menu opens the pad's own menu
(`padMenu`): back to the pad, Skin and layout, Settings, join again once the link closed, or play
the game on the phone. The page takes no pinch, double-tap zoom or selection, as in play (gesture
guards). A browser goes full screen only on a click or a key on its own computer, never on a
gamepad's press or a phone pad's: refused, full screen waits for the next click or key there, and
the menus' Full screen button says "Click to go full screen" (`isWaiting` in the screen package).

## One app

The arcade, its leaderboard, its supporters, its credits and its wallpapers are screens of one React app, so a tap
between them changes the screen in the page, never through a load: on a phone's link a move to the
supporters took about 1.3 s, 47 files coming again every time, and now shows at once. Each still has
a page of its own on disk, in `arcade/pages/` (`index.html`, `leaderboard/index.html`,
`supporters/index.html`, `credits/index.html`), with its own title and
link-preview tags, which a visitor can open directly, reload or share. Every page starts the same
app, `/src/main.tsx`, and names the screen it opens on (`<div id="root" data-screen="supporters">`).
`pages/` is Vite's root and the code sits beside it, so `vite.config.ts` aliases a page's `/src/` to
`arcade/src/`.

- **The app** (`main.tsx`, `App.tsx`): the arcade's services are made once for the page, outside
  React (`createArcade` in `services/arcade-context.tsx`): its preferences, one appearance, one
  sound and the analytics, with what they take from the browser passed in (`browser-ports.ts`), so
  the tests hand them fakes. Every screen reaches them with `useArcade()`. React Router follows the
  address, and TanStack Query holds what the screens read from the API (`api/`): a screen shown
  again uses what it read, and reads again after a minute.
- **Screens** (`screens/`): one folder per screen, which no other screen loads; `renderScreen`
  (`screens/render-screen.tsx`) is the one place that loads them, so the stack renders a screen by
  its id. `SCREENS` (`navigation/routes/screens.ts`) names each screen's path and depth, and
  `SCREEN_HEADS` (`screen-heads.ts`) its title, description and canonical address, which the app
  writes into the head as the screen on top changes.
- **Addresses**: a screen shows under another's address (the arcade sits under the supporters when a
  visitor opened them), so every address in a screen resolves against the arcade's root
  (`useArcadeUrl`, `arcadeRoot` in `screens.ts`), never against the page.
- **The stack** (`ScreenStack.tsx`, `stack-model.ts`, `stack.css`): like an iOS navigation stack, the
  arcade is always at the bottom and the leaderboard, the supporters or the credits are pushed over
  it. Each screen is
  a layer of its own, which scrolls on its own, so the arcade comes back as it was left, at its own
  scroll; a screen popped or covered goes once its slide ends, and the arcade stays, unseen and
  inert. A move is a push to a deeper screen, a pop to a shallower one, and between two pushed
  screens a push on a link and a pop on the browser's back. The arcade's keys and pad are its own
  only while it is the top screen (`useIsTopScreen`).
- **Back** (`use-back.ts`, `PageBar.tsx`): a Back link (`data-back`) goes back through history when
  the screen before is the arcade, so it comes back as it was left; a page loaded from the arcade
  goes back through history too (`cameFrom`, `back-link.js`), so the browser brings the arcade back
  from its back/forward cache; opened on its own, Back takes the arcade in, sliding the way Back
  does. A click that opens a tab is left to the link.
- **Motion** (`stack-motion.ts`): on a phone a push slides the screen arriving in from the right
  with a shadow on its edge, over the one left, which slides a little left and dims, and a pop plays
  it backwards, on the navigation tokens (`--duration-navigation`, `--easing-navigation`). With a
  mouse or trackpad (`@media (hover: hover) and (pointer: fine)` in `tokens.css` sets
  `--motion-navigation: zoom`) the arcade moves like a desktop app instead: a push zooms in, the
  screen arriving growing into place as it fades in, and a pop zooms back out, only opacity and scale
  changing so the compositor plays it alone. With reduced motion the screen only fades, as iOS
  dissolves.

`arcade/test/integration/page-motion.test.js` finds every `index.html` under `arcade/pages/`, and
fails for one that does not start the app, name the screen `SCREENS` knows by its path, or (over the
arcade) have a Back link to it; a new screen of the arcade does all this (the rule is in
`CLAUDE.md`). The games are pages of their own and keep their own launch.
`arcade/test/regression/bugs/arcade-pages-reload.test.js` holds the arcade to changing screens
without a load.

## Request flow

1. `GET /` serves the built `index.html`, which loads the app (`build/main-<hash>.js` and its
   stylesheet). The arcade fetches `api/games`.
2. `GET /api/games` reads every `apps/web/games/*/game.json` and returns `{ games: [...] }`. The
   list needs no database: adding a game folder adds it. A game not ready yet says
   `"listed": false` (Naga Eleven, for now): it is built and played at its own address, but the
   catalog leaves it out, so neither the home page nor the sitemap shows it.
3. Play opens `games/<id>/`, which serves that game's `index.html`, or the `url` of a game hosted
   on its own site.
4. The supporters screen fetches `GET /api/supporters`; its donate sheet sends `POST /api/supporters`.
   Steel & Dust reads the same list, by address (`../../api/supporters`) as its way back to the
   arcade is, for the credits that roll once its last mission is clear: as the game loads, and again
   as its last boss falls, so a gift made during the run is named. It shares no code with the arcade
   to read it (`games/steel-and-dust/src/ui/credits/`).
5. Steel & Dust reads and posts its online leaderboard: `GET /api/leaderboard?game=<id>`,
   `POST /api/leaderboard/tickets` as a run starts and `POST /api/leaderboard` as one is posted (see
   Leaderboard API).
6. The wallpapers screen reads every wallpaper's likes and downloads, `GET /api/wallpapers`, and
   sends a like or its taking back, `POST /api/wallpapers/likes`, and each download,
   `POST /api/wallpapers/downloads` (see Wallpapers page).
7. `GET /api/health` answers `{"ok":true}` once the supporters, scores and wallpaper tables answer (Railway's
   health check).

The arcade runs on Railway as one service: the same server sends the pages and the API, from one
address (`docs/deploy-railway.md`). `router.js` matches an API path and its method (`HEAD` goes to
`GET`, another method gets 405 with `Allow`); every other path is a static file, for `GET` and
`HEAD` only. A file asked for in parts, as a video asks for a trailer (`Range: bytes=…`), gets just
that part (`206`, `routes/byte-range.js`), or a `416` past its end: Safari plays no video from a
server that answers its first question, the first two bytes, with the whole file.

**Only the arcade's own pages call the API.** The server sends no CORS headers, so another site's
script can't read an answer, and a CORS preflight (`OPTIONS`) gets 405. Every API request whose
`Sec-Fetch-Site` is `same-site` or `cross-site`, or whose `Origin` names another host than `Host`,
gets 403 (`security/request-origin.js`), and a `POST` must carry an `Origin` of its own host, which
every browser sends. A script outside a browser can write any header, so the gifts also rest on the
rate limit and the checks below.

**The build.** `npm run build` (`vite build --config apps/web/arcade/vite.config.ts`) has Vite build
the five pages of `arcade/pages/` into `dist/` (`base: './'`, so the same files work under any path)
and copy what it never touches beside them, each from where it lives (`AS_IS` and `sourceOfAsIs` in
`as-is-files.js`: the games from `games/`, and the art, `robots.txt`, `sitemap.xml` and
`appearance-early.js` from `arcade/public/`), then builds the service worker (see Offline). `dist/`
is laid out as the arcade's address: the pages, `assets/`, `games/` and the rest at its root, and
Vite's own files in `build/`; the pages link the art in `assets/` as it is (the icons in
`assets/icons/`), not copies of it. Each game's page is built on the way
(`arcade/build-steps/bundle-game.js`): the modules each of its module scripts loads are joined
into a few bundles in the game's own `build/` folder, as they are
written and minified, kept to ES2021 (`es2021`), with names that change with their content; the page
is pointed at them and the modules are left out. Steel & Dust's 925 modules, thirty imports deep, were
about 1,150 requests a load, each through the arcade's worker, and one that failed held its start; it
now loads three bundles. The packages a game imports are joined into its bundles like its own
modules, so a game still loads nothing from outside its folder, and its `offline.json` names the
bundles. Players mostly come on phones, many on Android ones that are years behind, so Steel & Dust
runs on Chrome 85 and Safari 14: its code and the packages are ES2021 and call no built-in newer than
those (the game's `.at()`, `Object.hasOwn` and `findLast` have stand-ins in its `src/lib/`, and the
packages, which load nothing of a game's, call none), which
`test/regression/bugs/older-phone-built-ins.test.js` checks. Each build has a version (`build-version.js`), SemVer with the build after a `+`, as
`1.0.0+5f272d9`: the release is the `version` in the root `package.json`, and the build is the commit
Railway deploys (`RAILWAY_GIT_COMMIT_SHA`), else the one checked out, else the time of the build. The
release is raised by hand, in the commit that ships the change: MAJOR for a change that breaks what a
player keeps (their saves, an installed arcade), MINOR for something new (a game, a screen, a mode),
PATCH for fixes and tuning (`npm version minor --no-git-tag-version`). It writes the version into
each page's head (`<meta name="arcade-version">`) and into `version.json`, the version the server
holds now (see A new build). Railway builds on each deploy and `npm start` serves `dist/`; it refuses to start without a
build. Vite names each module and stylesheet it builds by its content, under `build/`, so the server
lets a browser keep those for a year (`immutable`) and has it check everything else on each visit
(`no-cache`). Every file carries an `ETag`, a hash of its content (`routes/file-tags.js`), so a check
of a file that has not changed costs a `304` and no body, even across deploys. `npm run dev`
serves the pages and modules from Vite as they are written (`createDevFiles` in `routes/app-files.js`,
on `arcade/vite.config.ts`), with hot reload, and the as-is files and the packages from where they
live on disk (`AS_IS_SOURCES`), each game's modules unbundled. They sit beside the arcade on disk but
under it in its address, so the static handler takes `mounts`: the first segment of an address
(`games`, `assets`, `robots.txt`…) names the folder or file it is sent from. The tests' server sends
the arcade as it is written, with no Vite and no build (`createSourceFiles`): the as-is files
through the same mounts, everything else from `arcade/pages/`; `arcade/test/support/arcade-files.js`
finds a file by its address the same way (`fileAt`, and `fileLoadedBy` for what a page loads).
If a game's module fails to load, fails to come down at all (a dropped
connection, a phone that slept mid-load), or its load hears of no file coming in for 15 seconds (a
request that never answers), its page reloads itself under a fresh address, each try a second
later than the last, up to three times (`src/boot/boot-recovery.js`). The page's first script
watches for it and loads nothing more (`src/boot/boot-watch.js`), so the loading screen's own
modules are watched too.

## Leaderboard API

A game with an online leaderboard names in its `game.json` what a run of it can be (`leaderboard`:
`heroes`, each an `id` and the `name` the game calls it, `missions`, `difficulties`, their names
easiest first, and `maxPointsPerSecond`), checked with the rest of the entry
(`catalog/leaderboard-rules.js`). `api/games` passes the heroes, missions and difficulties on to the
arcade, which shows the board with their names, but never the scoring pace, which is the server's
check alone. The server reads the rules once, as the first board is asked for
(`leaderboard/board-rules.js`), so it checks a score without knowing the game; a game with none has
no board (404).

- **Boards.** `GET /api/leaderboard?game=<id>` answers both boards at once:

  ```json
  {
    "weekStart": "2026-10-26",
    "week": [
      {
        "name": "Sok Dara",
        "score": 48210,
        "mission": 8,
        "hero": "bokator",
        "difficulty": 1,
        "seconds": 1500,
        "cleared": false,
        "date": "2026-10-28",
        "poster": {
          "avatar": "https://…cloudfront.net/posters/steel-and-dust/9f2c…-192.jpg",
          "images": [
            { "width": 640, "url": "https://…cloudfront.net/posters/steel-and-dust/9f2c…-640.jpg" },
            {
              "width": 1200,
              "url": "https://…cloudfront.net/posters/steel-and-dust/9f2c…-1200.png"
            }
          ]
        }
      }
    ],
    "allTime": []
  }
  ```

  the ten best runs since Monday at midnight in Phnom Penh (`weekStartOf`, `arcade-time.js`) and
  ever, a tie ranked by who got there first. Every player who opens the board reads the same rows,
  so the server answers from one read of the database for 15 seconds, readers who come while it is
  under way wait on that same read, and a score that changes either board drops it at once
  (`board-cache.js`).

- **Tickets.** A score cannot be checked move by move, so each run starts with
  `POST /api/leaderboard/tickets`, which answers a ticket the server signs (HMAC-SHA256) with the
  time it gave it and a random nonce (`run-tickets.js`). It costs no write. The secret is kept in
  the database (`server_secrets`): the first server to start makes it and every server after reads
  the same one, so a ticket given before a deploy is good after it; without a database it lives as
  long as the server.
- **Posting.** `POST /api/leaderboard` takes `game`, `name`, `score`, `mission`, `hero`,
  `difficulty`, `seconds`, `cleared` and `ticket`, and checks the whole score before writing
  anything (`post-score.js`): a name of 1 to 20 characters, counted by code point as a Khmer name
  needs, its spaces squeezed and composed as one form (NFC), of letters of any script with their
  marks, digits, spaces and `. ' _ -` only, so no markup, emoji or line break (`read-name.js`), not a
  link (`www`, `.com` and the like), and with no slur in it, matched as whole words so Cassandra and
  Dickson stay, the worst also spelled out with gaps, and Khmer inside the name
  (`blocked-names.js`); whole numbers in the game's ranges; a hero it has; a clear only on the
  last mission; no more points than the time could earn (`maxPointsPerSecond` a second, with the
  first minute's up front, `read-score.js`); then the ticket: signed here, at most 30 days old, and
  at least as old as the time the run claims, give or take 30 seconds. Posting a made-up score
  means waiting out the time it claims. The ticket's nonce is stored with the score, unique, so a
  ticket is spent once (409). It answers 201 with where the run placed, this week and all time.
- **Posters.** A run's poster, the picture of it the game draws, goes up just after its score with
  `POST /api/leaderboard/posters`: `game`, the `ticket` the run was posted with, and `images`, the
  poster in each size the board shows (`poster-files.js`), as base64. Every game's poster has the
  shape of a link preview, and comes with a square cut out of it: `avatar` (192x192 JPEG, at most 30
  KB), the run's face on the board, `medium` (640x336 JPEG, 120 KB) for the board's first place, and
  `large` (1200x630 PNG, 400 KB, so its pixels stay crisp) for the whole poster, which loads only
  once a player opens it. The server checks each size is the image and shape it says
  (`read-poster.js`, `image-size.js`) but cannot check what it shows, so a poster can be taken down
  by hand (`docs/deploy-railway.md`). The ticket proves the poster is that run's: it must be signed
  here, and its run posted in the last ten minutes, not hidden and with no poster yet (409). The
  files go up under a random name, `posters/<game>/<24 hex>-<width>.<jpg|png>`, before the run names
  it in its `poster` column, so the board never shows a poster still on its way, and the board
  answers each run with its avatar's address and every poster size's (`poster`, or `null`). Without
  file storage (`S3_BUCKET` unset) posters are turned away (404) and the board shows none.
- **Guards.** Tickets, scores and posters come only from the arcade's own pages (an `Origin` of its
  own host), as gifts do, in JSON of at most 2 KB (a poster's at most what its three sizes may weigh
  in base64, about 750 KB); a visitor gets 30 tickets, 10 scores and 10 posters in 10 minutes, a
  poster counted before its body is read. A cheat's score is hidden, not deleted, with
  `UPDATE scores SET hidden = true WHERE id = …` (`docs/deploy-railway.md`), which takes its poster
  off the board with it.

The scores live in one `scores` table (`0002_scores` in `db/migrations.js`, and its `poster` from
`0003_score_posters`, which takes only a key `newPosterKey` could have made, `0004_poster_key_shape`)
with the table's own checks, an index for the all-time board (`game, score DESC, id`) and one for
the week's (`game, created_at`), both without hidden rows.

## File storage

The server can keep files in S3 and send them from CloudFront (`src/storage/`), where it keeps the
runs' posters (see Leaderboard API) and the wallpapers (see Wallpapers page); `main.js` opens it
(`open-storage.js`). It is on once
`S3_BUCKET` is set, with `AWS_REGION` and
`CLOUDFRONT_URL` (an `https:` address), and signs in with the AWS key in `AWS_ACCESS_KEY_ID` and
`AWS_SECRET_ACCESS_KEY` (on a Mac, the one in `~/.aws`). `putFile` takes a key, the file and its
type, and answers the file's CloudFront address; with `downloadAs` (letters, digits, `. _ -`) it is
sent as an attachment under that name.

- A key is letters, digits, `. _ -` and `/`, with no part that starts with a dot, at most 300
  characters (`file-keys.js`), so it is its own address and cannot climb out of its folder.
- CloudFront and browsers keep a file a year (`immutable`), so it never changes under its key: S3
  refuses a second put of a key (`If-None-Match: *`, 412), and a new version goes up under a new name.
- The bucket is private. Only CloudFront reads it, and the server's AWS user may only add files
  (`docs/deploy-railway.md`, File storage).

`npm run storage:check` puts a small file under `checks/` and reads it back through CloudFront.

## Offline

The arcade works offline like an installed app, and so does each game once it has been played here
(`arcade/src/service-worker/`, a service worker of plain modules that loads nothing of the app;
`register-worker.ts` in `services/updates/` registers it from the built app in every browser,
`npm run dev` runs without it). Morodok Angkor lives on its own site and is not kept.

- **The arcade** (`arcade-cache.js`): the build writes the worker with the list of what it keeps
  (vite-plugin-pwa's `injectManifest`, in `vite.config.ts`): the five pages, the built modules and
  styles, the arcade's art, `appearance-early.js` and each game's card art (`catalog-art.js`), each
  with a revision. Installing fills one cache named by that list and, once it is all in, takes over
  at once; a page open on the old build keeps what it loaded, its next load is the new one, and the
  builds before go. The pages and files come from that cache, so the arcade opens without the network.
- **A slow network** opens the arcade as fast as none: no page waits on another site before it
  draws (`test/regression/bugs/arcade-on-a-slow-network.test.js`), since a stylesheet from one held
  the page, and the app's module with it, as long as a slow network took, while offline it failed at
  once. So the arcade's font, Inter, ships with it (`src/styles/fonts.css` and `fonts/`, latin and
  latin-ext cut as Google Fonts serves them, with its `OFL.txt`), kept with the build's files.
- **The API** (`api-cache.js`): the games change only with a deploy, so the worker answers
  `api/games` from its last answer at once and reads the network behind it for the next visit (the
  network's answer only when it has none). The supporters and the leaderboard change with each gift
  and score, so they are read from the network first, and the last answer stands in offline or once
  the network has taken `NETWORK_LIMIT_MS` (3 s); its late answer is still kept for the next read.
  The worker reads the games and the supporters once as it installs, since the first visit read them
  before it was there. A gift sent offline fails as it always did, saying so.
- **A game** (`game-cache.js`): a game is kept once the player saves it (see Saving a game), and
  the whole of it comes down: the build writes each game's `offline.json` (`game-files.js`), every file it may load
  as it is played (not its screenshots, link-preview art, trailer or notes, nor a sprite that has a packed
  copy of itself in `packed/`, which only the packer reads) and a revision that changes with any of
  them. Only the game's own folder comes down, so a game keeps its fonts there too (Steel & Dust's
  Silkscreen, `assets/fonts/`): a font from another site, like Google Fonts, is lost offline. Each file is checked with the server, so what the game has just loaded for itself costs a
  `304`. A game is played from its download only once every file of one revision is in, marked last,
  so a half download, or one across two deploys, is never played: the list is read again before the
  mark, and a deploy that landed meanwhile has its own revision brought down instead. Until then it
  comes from the network as before, and offline it says so. A play saves nothing the player has not saved, but it
  keeps a saved game fresh: after a deploy that changes the game, the next play brings the new
  revision down behind the old one, which it plays meanwhile. A page plays the revision it opened on
  to the end, even once the new one is in (the oldest whole one, `completeGame`), and the play after
  opens the new one and lets the old go (`keepNewestWhole`), since letting it go as the new one came
  in mixed the new revision's files into a page still loading the old. The worker works out which
  revision a game plays once, and again only as one comes in or goes, so each of its files reads one
  cache. A download waits while the game asks for files of its own, carrying on once it has asked
  for none for two seconds (`game-activity.js`), so on a phone the game's own files come first. A
  prefetch of a game's page (the home's speculation rules) downloads nothing. A video (a trailer) is
  left to the network (`routes.js`): it plays from the byte ranges it asks for, which the whole files
  the worker keeps cannot answer.
- **Saving a game** (`game-downloads.js`): the player saves a game, and removes it, with the
  arcade's buttons; a play never waits for a download. The worker answers `api/offline/<id>`: a GET
  with `saved` once a revision is whole, else `saving` with how many of its files are in (`done`,
  `total`), `failed`, or `not-saved`; a POST starts the download; a DELETE removes every revision
  of the game, whole or half come down, and stops one on its way, so a removed game stays removed.
  Looking never downloads, so showing the buttons spends no data. One download runs per game,
  shared by a save and a play keeping it fresh. The server has no such address, so where no worker
  runs the arcade offers no save.

- **A new build** (`arcade/src/services/updates/`: `update-check.js`, `arcade-version.js`,
  `newest-worker.js`; the home's `UpdateBanner.tsx`, `use-update.ts`): the pages come from what the
  worker keeps, so an arcade
  left open, or opened from the worker's copy, runs the build it loaded after a deploy, and a load
  before the new worker has taken over opens the old build again; an installed arcade that a phone
  brings back without a load could stay old for days. So the arcade compares its page's version
  with `version.json` as it opens and each time it is shown again (`visibilitychange`), past every
  cache (the worker leaves `version.json` to the network). When the server holds a newer build, it
  has the worker fetch it (`registration.update()`) and waits until it has taken over, then the home
  shows a banner, New version ready, whose Reload opens the new build at once. It takes the
  banners' place first (`has-update-banner`), as the others come again after the reload. Nothing
  reloads by itself, so a gift under way is never lost. The credits screen names the version the
  page runs, as Version 1.0.0 (5f272d9) (`arcade/src/screens/credits/version-label.js`). A new build is one whose
  version differs, so a redeploy of the same commit asks no one to reload. `npm run dev` writes no
  version, so it never asks.

`arcade/test/integration/service-worker/worker.test.js` runs the worker's answers against fake
caches and a network that can go away.

## Home page

The arcade's home screen (`arcade/src/screens/home/`: `HomeScreen.tsx`, its state and what its
controls do in `home-context.tsx` and `home-actions.ts`, and a folder for each of its parts:
`top-bar/`, `hero/`, `spotlight/`, `carousel/`, `library/`, `offline-saves/`, `details/`,
`launch/`, `banners/`, `coffee/` and `inputs/`, its keys and pad) is a game hub like the Apple TV app: the selected game's key art fills the top of the
screen behind a carousel of 16:9 cards, and a library of every game sits below. Type follows Apple's
text styles (Large Title, Title, Body, Subheadline, Footnote) in SF Pro on Apple devices, with Inter
standing in for it elsewhere (see Offline: it ships with the arcade); buttons are Apple's Play pill
and frosted glass ones (`buttons.css`).

It comes in Apple's dark and light appearances. Dark is the default set of tokens in `tokens.css`;
`:root[data-appearance='light']` swaps in the light colors, a lighter shadow, side cards that dim
less, and a painting left untouched down past the cards that frosts toward the bottom, behind the
title and buttons: a blur on its own layer (`.hero__frost`), faded in by a mask, under a wash of
white that starts there too. Over the bare painting the top bar and the prompt turn white with a
soft shadow; the hero's `data-backdrop` (`art` or `plain`) keeps them dark over a teaser's plain
backdrop. The root's `data-appearance`
follows the device, and the sun and moon button in the top bar flips it (`appearance.js`, which
cross-fades the page through a view transition). The choice is kept with the device's appearance at
the time, so when the device next changes (at sunset, say) the arcade follows it again.
`appearance-early.js` (`arcade/public/`, at `/appearance-early.js`), a classic script in the head,
sent as it is since Vite would not bundle it, sets the attribute before the first paint, so a
light screen never shows dark first; a test holds it to the same choice as `resolveAppearance`.

- **Top bar** (`topbar.css`): the arcade's name with the supporters, appearance and sound buttons.
  It heads the home outside the hero and takes no room of its own, so the painting runs up under it.
  Like an iOS 26 navigation bar over a scroll view, it stays at the top as the arcade scrolls: clear
  over the painting at the top, the arcade fades out under its soft edge (see the end of the credits
  page's section) once anything passes under it (`--scroll-home-condense-*` in `tokens.css`), and in
  the light appearance its name turns from the white it wears over the painting to the label color.
  It follows the hero's backdrop through `:has()`. That runs on scroll-driven animations alone, and a
  browser without them keeps a plain bar that scrolls away with the hero.
- **Hero** (`Hero.tsx`, `Spotlight.tsx`, `spotlight-motion.js`, `hero.css`): the game's `banner` (its `poster`, a tall crop, on
  narrow screens) cross-fades in behind a dim, under one slow Ken Burns zoom on the whole stack. Its
  title, genre line and first sentence rise in under the carousel, over Play, Details and a heart; a
  swipe that lands mid-rise carries on from where the text is, so quick swipes never blink. Between
  a game and a teaser the buttons change, so they fade out, change unseen and rise back in turn
  (`use-action-row.ts`, `action-swap.js`), each on its own, since an opacity on their row would cut the glass buttons'
  blur off from the art. The heart pops only when tapped.
- **Carousel** (`Carousel.tsx`, `carousel-layout.js`, `carousel-motion.js`, `carousel.css`): each card shows its game's
  `screenshot`, a frame of play, so it never repeats the key art behind it. Two Coming Soon teasers
  (`coming-soon.js`) follow the games: a dark slate with a slow sheen, a dark backdrop, and a quiet
  Coming Soon in place of Play. They move like games but open nothing (the card shakes and a low
  knock plays), and they stay out of the library and the favorites. The cards loop. A card's
  slot is a plain function of its distance from the selected one: the center card is full size and
  ringed in Apple's system blue (the selected tile below wears the same ring), the next ones shrink,
  dim and sit edge to edge, and from the third on they are hidden. React only puts the cards on the
  page; each turn (`card-motion.js`) writes each card's slot as custom properties (`--side`,
  `--shift`, `--scale`, ...), which the CSS turns into one transform, so every move is a compositor
  transition on the spring easing. A card that comes round the loop slides in from out of sight
  beyond its new place, and a copy of it slides out by the side it left. Arrows and A/D, the round arrow buttons, a click on a side card, a swipe
  (`gestures.js`) and a sideways trackpad scroll move it; a click on the center card opens its
  Details sheet, and Enter or Play opens the game.
- **Library** (`Library.tsx`, `use-library.ts`, `library-filter.js`): a grid of tiles
  under an iOS segmented control: All (eight, then Show more), Recent (newest first) and Favorites.
  A tile selects its game and scrolls the hero back into view. Favorites, recent games and the sound
  switch are kept in `localStorage` (`preferences.js`); a browser that refuses storage just starts
  fresh. The arcade opens on the game played last. The library reads the favorites and the games
  played as it changes filter or page and when asked, so a game opened is in Recent once the arcade
  is back from it, not while its card flies.
- **Save for offline** (`SaveButton.tsx`, `OfflineTag.tsx`, `save-button.css`,
  `use-save-status.ts`, `use-offline-saves.ts`, `offline-saves.js`, `offline-save.js`): a small
  round cloud-download button floats on the center card's top corner (one for the carousel, coming
  in again once each new card has turned to the center) and on the corner of each tile, and keeps
  one of the arcade's own games for offline (see Offline). While it saves, a ring around it fills
  with the share saved. A saved game wears an Available offline tag on its art (every card and tile, and the
  details sheet), and its button turns into a trash can, red under the pointer, that asks before
  removing the game (`RemoveSaveSheet.tsx`, `use-remove-save.ts`, a small sheet whose Remove is
  Apple's red). Its tooltip, one short line on hover after a beat or on keyboard focus, says what a
  tap does or how far the save has got; the button's name says it all aloud, so the tooltip and the
  tag are only for the eye. One store holds every game's status for the home screen, so the card,
  the tile and the details sheet show the same save; it asks the worker as a game first shows, every
  half second while one saves, again for each game back from a play, and again as the worker takes
  the page over (`use-worker-takeover.ts`, its `controllerchange`): the arcade's first page, an
  installed arcade's first open among them, loads before the worker is in, so its first question
  reached the server, which has no such address. Only the answer to a game's last question counts,
  so one from before the worker that comes back late changes nothing. The ring and tooltip are
  drawn inside the button, so a fade of the button takes them along. Where no worker answers, or for
  a game on its own site, no button shows.
- **Details** (`DetailsSheet.tsx`, `use-details.ts`, `sheet.css`): a `<dialog>` form sheet with the whole description
  and the controls, centered on wide screens and rising from the bottom on phones. Beside its Play,
  Save offline (`SaveOffline.tsx`) is the same save as the round buttons, spelled out: it asks the
  worker again as the sheet opens, fills a ring with the share saved while it saves, then reads
  Remove offline copy once saved (asking first, in a sheet of its own), or Try again after a failed
  save. While it is up
  the page behind holds still (`has-open-sheet` on the root), since a modal dialog alone lets iOS
  Safari and a mouse wheel scroll the arcade under it, and the sheet itself takes the focus. Every
  sheet of the arcade works through `use-sheet.ts` over `sheet.js`: it shows while its screen asks
  for it, Escape and a tap on the dimmed page close it with its animation, and a screen that goes
  takes its sheet down at once. On a phone (`sheet-phone.css`) it is UIKit's page sheet: it slides up
  opaque under a grabber, and the screen under it dims and blurs, staying its full size.
  A finger pulls it down from its top (`sheet-gesture.js` over the plain `sheet-drag.js`): the sheet
  follows it, the dimming lifts as it goes, and on letting go it closes past a third of its height
  or on a flick, else springs back. The first move decides, since iOS Safari ignores a
  `preventDefault` once a touch scrolls: down from the top pulls, anything else scrolls.
- **Trailer** (`DetailsMedia.tsx`, `trailer-player.js`, `trailer.css`): a game's `game.json` may
  name a trailer, an `.mp4` (MP4, H.264 and AAC, is the one kind every phone plays) in its
  `assets/trailer/` or at an `https:` address of its own, such as a CDN (`catalog/trailer-rules.js`,
  checked again by the arcade, `view-models.js`), and `trailerSmall`, a lighter copy of it. The small
  copy plays on a phone (the sheet's own `max-width: 40rem`), under a data saver or on a slow network
  (`navigator.connection`), the full one elsewhere (`trailerFor`). Steel & Dust's are on its CDN, a
  1080p and a 360p copy; Morodok Angkor's promo video is there too, one 720p copy light enough
  for a phone. The Trailer button on the details sheet's art (the only way to it, so the entry screen
  keeps to Play, Details and the heart) plays the trailer in place of the art, Play right under it. It starts in the tap that asked for
  it (`flushSync`), with sound, since a browser lets sound play only then; muted where the browser
  still refuses, or where the player turned the arcade's sound off. It shows no controls, so nothing
  covers it: a tap on it (or Enter or Space) plays it, brings its sound back, or pauses it. It
  stops, and stops downloading, as the sheet closes, and the sheet shows the art again the next time.
  No save keeps it, and one on another site never passes through the worker.

Opening a game plays an app-launch animation before the page changes
(`arcade/src/screens/home/launch/launcher.js`, made on the first launch by `use-launcher.ts`), like
opening a game in Apple Arcade: a panel grows from the card to fill the screen while the home zooms
away behind it, and the card's art, still sharp, moves to rest in the middle of the screen at the
size of a large card (`launchArtRect`), a little above center. Behind it the same art fills the
panel, blurred and dimmed (`.launch__backdrop`), so every game opens into its own colors; the colors
of the art's corners (`launch-splash.js`) stand in while it cannot be drawn. The game's name rises
in under the card as the screen fills, and Apple's activity indicator joins it only if the game
takes a moment to load (`launch.css`). The banners and the coffee button float outside the home, so
the root is marked `is-launching` while a game opens and they leave with it rather than stay sharp
over the launch. It
flies from the carousel card, or from the library tile when the carousel has scrolled out of sight
(`launch-source.js`). The keyframes are plain functions of the art's box and the screen
(`launch-geometry.js`), and their timing comes from `--duration-launch` and `--easing-launch` in
`arcade/src/styles/tokens.css`. When the browser brings the page back from its back/forward cache, the panel
shrinks back into the card and the Recent list catches up. A game's own way back should go back in
the tab's history when the arcade opened it, as the games' Back to arcade does
(`packages/host/src/arcade-exit.js`); loading the arcade again would start it over. With reduced motion the game opens at
once, and the zoom, the slides and the rises are off.

Every interaction has a short sound (`sound-cues.js`, in the arcade's sound service,
`arcade/src/services/sound/`): one crisp click, `switch`, both as a card
moves into the center and as the segmented control changes, a rising C major chime and a breath of
noise on Play, a pop for the heart, and airy sweeps for the sheet and for coming back. They are synthesized with Web Audio
(`sound-synth.js`), so the home page ships no audio files; `sound-player.js` makes the audio context
on the first cue, which always follows a tap, click or key press as browsers require, and plays
everything through one master gain and a limiter. The speaker button in the top bar turns them off.

The arcade installs as an app (`arcade/public/assets/manifest.webmanifest`, standalone, its scope
the whole arcade with every game in it). Its logo is a white joystick on an orange to pink gradient,
in front of the title in the top bar and on every icon; `tools/arcade_icons.py` draws all sizes into
`arcade/public/assets/icons/`, run it again after changing the design. Opening the installed arcade shows the
icon in the middle of black: Android draws that screen itself from the manifest, while iOS shows only
an image the page links for its exact screen, orientation and appearance, so `tools/arcade_splash.py`
draws one for each iPhone and iPad, on black and on white for light mode (each the page's own
background), into `arcade/public/assets/splash/` and the build links them all from every
page (`arcade/build-steps/startup-images.js`), named by the screen they fit. The worker keeps none:
iOS takes its launch screen as the arcade is added to the Home Screen. An install banner floats at the bottom (`InstallBanner.tsx`, `use-install.ts`,
`install.css`):
where the browser hands over its install prompt (`beforeinstallprompt`, Chrome and Edge) it offers
Install, and on an iPhone or iPad, where Safari installs only from its Share menu, it says where to
tap. It never shows inside the installed app, and Not now (or turning down the browser's dialog)
holds it back for two weeks (`install-offer.js`, the time kept by `preferences.js`). While it is up
on a short screen, the hero's buttons rise above it. Chrome prompts only for a page with a service
worker that has a fetch handler, which the arcade's offline worker is (see Offline).

A support banner floats in the same place (`Banners.tsx`, `use-support.ts`, the install banner's
styles with a heart for the icon, `support.css`) and asks a regular to chip in, with Support opening the donate
sheet (`supporters/#give`). It asks only someone back from a game who has opened 3 games or more
(`support-offer.js`; `preferences.js` counts plays, and a player from before the count was kept has
their Recent list). Back from a game means a game was opened since the banner last looked, so it
sees every way back: the Back button (the back/forward cache), Steel & Dust's own step back, a
reload, or a game on another site. Its very first look only takes the count, so no one is asked on
arrival. It never asks after a gift from this device (the supporters screen records it, and the
arcade reads it afresh, so a banner brought back from the back/forward cache, or uncovered as Back
pops the supporters screen, after a gift steps aside), nor while the install banner is up, so only one asks at a time. A banner left alone comes back in a
week, and Not now holds it back for 30 days.

## Search and link previews

The arcade lives at `https://www.khmerarcade.games/`. Search engines and link previews (Facebook,
Telegram, X, Discord) want whole addresses, so the few tags written for them are the one place the
pages name that domain; every other URL stays relative. Each page served here carries:

- a `<title>` and a description with the words people search for (Khmer, Cambodia, Angkor),
- `<link rel="canonical">`, its one address, since the bare domain and `www.` send the same page
  and a game page can be loaded under a query (`boot-recovery.js`),
- Open Graph tags and `twitter:card` `summary_large_image`, so a shared link opens into a picture.

The home, leaderboard, supporters and credits pages share `assets/social/entry-screen.jpg` (in
`arcade/public/`), the arcade's entry screen at
1200x630: the home page in its light appearance with Steel & Dust picked, taken in a 1200x630 window
at 2x and scaled down. A game shares a picture of its own from its own folder (Steel & Dust's title
screen, `games/steel-and-dust/assets/social/`). The home page also names the site for search results
in JSON-LD (`WebSite`). `robots.txt` (in `arcade/public/`, as `sitemap.xml` is) blocks nothing, as
Google renders the home page and its list comes from `api/games`, and names `sitemap.xml`, which
lists the home, leaderboard, supporters and credits pages and every game served here, but not one
on its own site. `arcade/test/integration/seo.test.js` fails when a page
is missing from the sitemap or its tags, or its picture is not a 1200x630 JPEG the server sends.

**Analytics.** Cloudflare Web Analytics counts visits to every page: Cloudflare adds its beacon at the
edge, so no file in the repo loads it. Google Analytics 4 counts what players do on the home page,
and only for those who say yes. On the live site (`LIVE_HOSTS` with a `MEASUREMENT_ID`, both in
`analytics-config.js`) a banner in the install banner's place asks first (`use-consent.ts`,
`Banners.tsx`, `consent.css`), and the install and support banners wait until it is answered. Allow loads Google's
tag (`google-tag.js`, with ads and Google signals off); No thanks loads nothing. The answer is kept in
`localStorage` under its own key in `analytics.ts`, not in `preferences.js`, since a browser can
still hold an older `preferences.js` after a deploy. Privacy choices at the foot of the page asks
again; a no after a yes turns storage off and clears the `_ga` cookies. `analytics.ts` sends an event only while a yes
stands. The events and their names are in `analytics-events.js`: a play (with the game and its
source: Play, Details, a card, the keyboard or a gamepad), a tap on a teaser, Details, the heart, the
library filters and Show more, the sound and appearance switches, each link to the leaderboard, the supporters and
credits pages, and the install and support banners shown, taken and turned down. Each one is sent
from where it happens, through the arcade's one `analytics` (`createArcade`). A copy run anywhere else (a laptop, the
tests) asks nothing and sends nothing.

A coffee button floats at the bottom right (`Coffee.tsx`, `use-coffee-note.ts`, `coffee.css`), round and in the orange the
maker picked for Buy Me a Coffee's own widget, which it replaced so no script of theirs loads. It
pops in a moment after the arcade opens, and a note pops out of it with the maker's photo and a
thank-you in Khmer (`lang="km"`, with the taller line Khmer needs), then steps back into it after
nine seconds; tapping the note opens the sheet too, and its own button puts it away. The sheet
(`CoffeeSheet.tsx`, `coffee-sheet.css`) offers both ways to give: Pay with KHQR, which pushes the
supporters screen with its donate sheet open (`supporters/#give`), and Buy me a coffee in their
yellow, which takes a card from anywhere in a new tab. Gifts on Buy Me a Coffee do not reach the
supporters list. On a phone the hero's buttons rise above the coffee button. The note sits beside
the button where it fits under them, as on a tall phone, where the hero stops growing and leaves room
below its buttons, and floats above them where it does not (`coffee-note-spot.js` measures when it
shows), so Play stays in reach. The button and note wait while a banner is up across the bottom.

## Leaderboard page

The arcade's own board, `leaderboard/` (`LeaderboardScreen.tsx` and the rest of
`arcade/src/screens/leaderboard/`, with a page of its own, `arcade/pages/leaderboard/index.html`;
it reads the board through `api/leaderboard/` and draws it with `components/board/`, which the
Details sheet's peek shares), is a screen pushed over the arcade like the
supporters and the credits (see One app), so a link to it (`khmerarcade.games/leaderboard/`) can be
shared with a picture of its own. A trophy in the top bar leads there (`#leaderboard-link`), on the
board of the game in the carousel when it has one, and so does See all under a game's top three in
its Details sheet, on that game's board. On a phone the top bar's four buttons
stand closer and the arcade's name a size smaller, and below 384 px wide the logo stands alone, the
name still read out with it (`topbar.css`).

- **What it shows.** A gold light from the top and a trophy badge, then This week and All time in a
  segmented control, then one game's board (a game has one when its catalog entry names it:
  `board-rules.js` reads its heroes' and difficulties' names into the game's card, as `board`): the
  game's icon, name and Play, then its top three (`Podium.tsx`): the first place across the board,
  its poster running to the card's rounded edge, drawn over it as the home page's game cards draw
  theirs, over a gold-lit bar with its medal, name, hero, how far it got and score (on a wide screen
  the poster and the words side by side), and second and third side by side under it, each with its
  avatar wearing its medal. The rest follow in an inset list, a row each: the avatar with its place on
  its edge, as the top three wear theirs, then name, hero and how far it got on one line, score and
  day. A long name or hero is cut short rather than wrapping. An empty board invites a first run,
  with Play.
- **Avatars and posters.** A run's avatar is its hero cut out of its poster, round (`RunAvatar.tsx`);
  a run posted without a poster shows the player's initials instead, in the monogram the supporters
  wear (`components/avatar/`). The first place shows its poster 640 wide, or the game's own painting
  (its `banner`) for a run with none, so a phone loads one poster of about 45 KB and an avatar of
  about 11 KB a run, the rows below the screen only as they come near (`loading="lazy"`).
  `read-board.js` keeps a poster only if its avatar and every size are `https:` addresses an `srcset`
  can hold (no space or comma); a run with any other keeps its place without one.
- **A run's sheet.** Every place and row is a button that opens its run in a sheet
  (`screens/leaderboard/run-sheet/`): its poster whole, with every size in its `srcset`, so a
  phone's screen loads the 1200 wide PNG and a computer's the 640; then its name, its place on the
  board shown and its day, and tiles of what it did, as Fitness shows a workout: score, how far it
  got, time, hero (two tiles wide, as a hero's name can run to three words) and difficulty. A run
  with no poster shows its avatar beside its name instead.
- **One game at a time.** With more than one game with a board, a row of them over the period picks
  whose board shows, like the App Store's categories, the picked one filled in the tint; a phone
  scrolls the row (`GamePicker.tsx`). With one game there is nothing to pick, so the row waits until
  a second game names a board. The game is in the address, `leaderboard/?game=<id>`
  (`board-route.js`), so a game's own board can be shared; one the address does not name, or names
  without a board, opens on the first. The screen reads the game from the address as it comes in and
  keeps it (`use-picked-game.ts`), since as Back slides it away the address is already the arcade's;
  a pick rewrites the address in place, so Back still leads to the arcade, and only the picked
  game's board is read. A pick counts as `pick_leaderboard_game`, with the game.
- **Reading it.** Each board comes from `GET api/leaderboard?game=<id>` (`leaderboard-client.js`),
  held by TanStack Query like the arcade's other reads (`use-board.ts`); the server answers every
  reader from one read of the database for 15 seconds, so showing the board costs nothing.
  `read-board.js` keeps only runs made of what a run is, and a name, free text a player typed, is
  only ever written as text, which React does. `view-model.js` (`components/board/`) gives each run
  its place, medal and labels (numbers and days through `Intl`, in `utils/format.js`, the day read
  in UTC so the day the server dated in Phnom
  Penh never shifts). The offline worker keeps the last answer for each game (`routes.js`), so the
  board shows offline as it was last read.
- **In the Details sheet.** A game with a board shows the week's top three under Play
  (`BoardPeek.tsx`, `peek.css`), the race to join before playing; it reads the board only while the
  sheet is open, and See all takes the sheet down as the leaderboard is pushed. Each way in counts as
  `open_leaderboard`, with where it was opened (`top_bar` or `details`).

## Supporters page

Every game is free, so the arcade thanks the people who chip in on a screen of its own,
`supporters/` (`SupportersScreen.tsx` and the rest of `arcade/src/screens/supporters/`, its donate
sheet in `donate/`, with a page of its own, `arcade/pages/supporters/index.html`; it reads and sends
through `api/supporters/`). It is part of the arcade, not a game, so it shares the home's tokens,
buttons, segmented control and notice, and follows the same light or dark choice
(`appearance-early.js`, `appearance.js`). Two links lead there from the home page:
a heart in the top bar (the heart alone on a phone, `support.css`) and a card under the library.
It is pushed over the arcade (see One app): it slides in, and its Back pops back to the arcade as it
was left. Its bar is the credits page's and the leaderboard's (`PageBar.tsx` and `page-bar.css` in
`arcade/src/components/page-bar/`): it stays at the top, and as the
large title scrolls under it, the page fades out under its soft edge and it shows Supporters small;
on a phone Back keeps its
chevron alone. Each screen's own CSS sets where its large title passes under the bar
(`--page-bar-condense-*`, from its `--scroll-*-condense-*` in `tokens.css`), and
`arcade/test/integration/page-bar.test.js` holds every screen over the arcade to it.

The list comes from the server, `GET /api/supporters`:

```json
{
  "currency": "USD",
  "supporters": [
    {
      "name": "Sok Dara",
      "amount": 25,
      "tier": "diamond",
      "date": "2026-10-20",
      "message": "Keep it free!"
    }
  ]
}
```

The list comes in the order the gifts were made, oldest first, the same for every reader, and each
page or game sorts it its own way (the supporters screen by Top or Recent, Steel & Dust's credits by
tier); one address with one answer is also the one the offline worker keeps. Each gift carries its
`tier` (`bronze`, `silver`, `gold` or `diamond`), named by the server from the amount
(`supporters/tiers.js`), so a game reads it without the arcade's code. No tier is stored: it follows
from the amount, so new steps need no migration.

The gifts live in Postgres, in one `supporters` table (`apps/server/src/db/migrations.js`): amounts
in whole cents, a `created_at`, and a `hidden` flag. The date sent is the day in Phnom Penh. Without
`DATABASE_URL` (a laptop, the tests) the server keeps them in memory until it stops; on Railway it
refuses to start without Postgres, since a deploy would wipe them (`railway.js`). Railway's
pre-deploy runs `migrate-cli.js`, which applies each new migration in its own transaction and
records it in `schema_migrations`; `npm run db:migrate` does the same against any `DATABASE_URL`.

**Giving.** Become a supporter (and Be the first supporter, under an empty list) opens a sheet in
three steps (`DonateSheet.tsx`, its steps in `DonateForm.tsx` and `DonateSteps.tsx`, the flow in
`use-donate-flow.ts`, `donate.css`, and the dialog through `use-sheet.ts`, as every sheet):

1. An amount (four quick ones, or any from $0.01 to $10,000 in dollars and cents), a name (empty
   gives anonymously) and a message. `donate-form.js` checks them, with the server's limits; a test
   keeps the two equal. As the amount changes, its tier shows under it (`tiers.js`): Bronze under
   $5, Silver from $5, Gold from $10 and Diamond from $25, one for each quick amount, with how much
   more reaches the next. A tier is a cut gem drawn in CSS (`tier.css`), in the podium's metals and
   a diamond blue with a glint; it pops when the tier changes. The server names each listed gift's
   tier from the same steps, and has the last word; a test keeps the sheet's steps equal to the
   server's.
2. The KHQR code (`arcade/public/assets/donate/khqr.jpg`, Wing Bank, NOV SOCHETRA) and the amount to send with any
   bank app that scans KHQR. A phone can't scan its own screen, so Save the code downloads it for
   the bank app's scan-from-photo. No one can see whether money arrived, so I sent it is the gift;
   it counts down for 10 seconds first (`pay-wait.js`, counted by `useCountdown` in
   `hooks/use-countdown.ts`), time to open a bank app and pay, so it is
   not a tap straight through. Back and Continue start the count again.
3. Thanks, with the gift's tier, a cheer (a rising arpeggio, `cheer` in `sound-cues.js`) and confetti
   bursting from the heart (`confetti.js` moves the paper, `confetti-view.js` draws it on a canvas
   for `--duration-confetti`, `use-confetti.ts`). The canvas is a popover, so while it plays it sits in the top layer
   over the whole screen, above the sheet; with reduced motion there is none. The list loads again
   with the new name, staying up until the new one is in, so it never blinks out to the spinner.

The server reads the gift again (`read-donation.js`): it squeezes spaces, drops control characters,
counts a name's characters as Postgres does (by code point, as a Khmer name needs), and holds the
table's own checks. It takes 5 gifts per visitor in 10 minutes (`security/rate-limit.js`), bodies
of at most 2 KB, and JSON only. Behind Railway's proxy the visitor is the last `X-Forwarded-For`
entry; the arcade's domain is proxied by Cloudflare, though, so that entry is a Cloudflare edge,
shared by every visitor it serves, and then the visitor is the one Cloudflare names in
`CF-Connecting-IP` (`security/cloudflare.js`). That header is believed only from Cloudflare's own
addresses, as anyone reaching Railway directly could write it too. A fake gift is hidden, not deleted, with
`UPDATE supporters SET hidden = true WHERE id = …` (`docs/deploy-railway.md`).

`readSupporters` (`read-supporters.js`) checks the list: an entry needs an amount above zero, an empty
name shows as Anonymous, and a date must be `YYYY-MM-DD`. Everything on the list is public, so a
supporter who wants no name gets an empty one, not a hidden one. `ranking.js` ranks by amount (equal amounts share a place: 1, 2, 2, 4) and
sorts by day for Recent; `view-model.js` turns the list into labels (money and dates through `Intl`,
whole amounts without cents), and the components only write them out (`SupportersLists.tsx`,
`SupporterParts.tsx`); the list comes through TanStack Query (`use-supporters.ts`). The top three stand on a podium with
gold, silver and bronze, second, first and third from the left, and everyone follows in a grouped list
under a Top and Recent switch that clicks like the home page's. Each supporter gets a round monogram,
colored by their name (`paletteOf` in `components/avatar/avatar-look.js`, which the leaderboard's runs
without a poster wear too); anonymous ones stay gray. Each row of the list wears its place on its
avatar's edge, as the podium does, in its medal for the top three and plain for the rest, and Recent
hides it, as a place there would read as a position in time. Beside each name, on
the podium and the list, a chip shows the gift's tier: its gem and name (`TierChip`), kept apart
from the place medals so a Gold gift in second place reads plainly. With no one on the list
yet the page says so and invites the first.

**Loading.** The arcade's screens swap their loading notice for what they load, or for an error,
through `LayoutSwap.tsx` and `layout-swap.js` (`arcade/src/components/layout-swap/`), given the blocks that change, so the screen
never jumps in one frame. It measures the blocks just before React changes them (the one thing only a
class component can do), lets the change happen and plays the difference; a change that lands while
the last still plays starts from where everything shows at that moment, as iOS animates a
layout change: what stays but moves glides from its old place on the spring (`--duration-rise`),
what goes leaves a copy where it stood that fades out (`--duration-normal`; the copy has no ids and
is inert, so it is never found, reached or announced), and what comes waits while the rest makes
room, then rises in, one after another. As the supporters come in, Become a supporter glides down
under the stats, which would otherwise shove it down 60px in one frame, while the spinner fades;
then the stats, the podium and the list rise in. On the home page the spinner fades out over the
stage's own fade-in (`stage-enter` in `hero.css`) and the library rises in under it. It moves
elements with the Web Animations API, on their own layer, so it never stops the slide in from the
arcade (see One app), which the list often lands in the middle of. With reduced motion, or without the tokens (the tests), the swap happens at once.
`arcade/test/regression/bugs/supporters-load-jump.test.js` holds the supporters page to it. The games and
the Details sheet load nothing this way, so they keep their own motion.

## Credits page

`credits/` (`CreditsScreen.tsx` in `arcade/src/screens/credits/`, its page
`arcade/pages/credits/index.html`) says who makes the arcade, like the profile card at the top of an
iOS contact, and is part of the arcade the way the supporters screen is: the home's tokens, buttons and
light or dark choice.
The home page signs off under the library with Made by Nov Sochetra (`made-by.css`), which leads
there; it sits after the controls hint, which touch screens hide, so every screen shows it.

It is mostly markup and CSS (`credits-links.tsx` lists its rows), pushed over the arcade (see One
app): it slides in, and its Back pops back to the arcade as it was left.

A photo of the maker and their brother as children heads the page, as an artist's photo heads their
page in Apple Music (`cover.css`, `assets/credits/childhood.jpg` in `arcade/public/`): it fills the top behind the bar,
drifts in the arcade's slow Ken Burns zoom and fades into the page. The photo is small, so a wide
screen shows it no wider than `--layout-cover-max-width`, its sides fading out too. The maker's own
photo (`portrait.jpg`) sits on its lower edge in a slowly turning glow of system colors
(`maker.css`), over a monogram in the logo's orange to pink that shows until it loads; the home
page's Made by line shows a small copy (`portrait-small.jpg`). The name, the lead and each group
rise in after one another on the arcade's spring. Its links are an inset grouped list like iOS Settings (`rows.css`), each with a
rounded icon in its service's color (`tiles.css`): Find me (Buy Me a Coffee first, then GitHub and
Facebook), Thanks to (the supporters page) and Made with (Inter, Kokoro). A row lights up while it
is pressed, and on a mouse its arrow nudges toward where it leads. The bar floats over the cover; as
the large name scrolls under it, the page fades out under its soft edge and it shows the name small,
as an iOS large title does. That runs on scroll-driven animations alone
(`arcade/src/components/page-bar/page-bar.css`, which the supporters and leaderboard screens
share), and a browser without them keeps a plain bar that scrolls away with the cover.
With reduced motion nothing rises, pops or turns. Its foot names the version of the build the page
runs (see A new build), so a phone that seems behind can be checked against the latest deploy.

The arcade's bar and every page's stay clear as in iOS 26, and what scrolls under one fades out
behind a soft edge (`arcade/src/styles/scroll-edge.css`, the class `scroll-edge` on the bar): a blur tinted
with the page's color (`--color-scroll-edge`, `--blur-scroll-edge`), strongest at the top and gone
a little below the bar (`--size-scroll-edge-fade`). Each bar sets where it comes in
(`--scroll-edge-start` and `--scroll-edge-end`). Where a blur cannot be masked the edge would end in
a hard line, so the bar frosts over with a material and a hairline instead, as iOS bars did before.
`arcade/test/integration/scroll-edge.test.js` renders every screen and fails for one whose bar does not
wear the edge. The games keep their own screens.

The arcade and the screens over it change like screens in an iOS navigation stack, in one page (see
One app): a push slides the screen arrived at in over the one left, and a pop plays it backwards.

## Wallpapers page

`wallpapers/` (`WallpapersScreen.tsx` in `arcade/src/screens/wallpapers/`, its page
`arcade/pages/wallpapers/index.html`) gives away wallpapers of the arcade's world for a phone and a
computer, pushed over the arcade like the credits (see One app). The home page leads there from a
card under its library (`WallpapersCallout.tsx`, `wallpapers-callout.css` in `screens/home/library/`),
like a story in the App Store's Today tab: on a phone the picture over the words, and from 48rem the
picture filling the card with the words on it, over a dark wash in their corner only, and a white See
all pill. Its picture turns through six wallpapers (`BANNERS`), each fading in over the one before
as it drifts closer, every six seconds (`use-banner-turn.ts`), and only while the card is on the
screen, the page is in view and no pointer or focus rests on it; with reduced motion it stays on the
first. Only the banner shown, the one under it and the next are drawn (`banner-turn.js`), so a
visitor loads three pictures, the next before its turn.

The pictures are 5K and 8K PNGs, 300 MB in all, so none of them ships with the arcade.
`tools/wallpapers/make_wallpapers.py` cuts each one (`tools/wallpapers/sources.json` names its file,
its place, its time of day and `focus`, where across the picture the phone's upright cut is centred)
into six files, each named by a hash of its bytes:

- `thumb` (640 wide WebP, about 25 KB) and `view` (1280) for the grid, which a phone fills two
  across from the small one (`srcset` and `sizes` in `WallpaperGrid.tsx`); the first two rows load at
  once and the rest as they come near (`loading="lazy"`);
- `view` and `large` (2560) for the sheet's preview of the computer's picture, and `phone-view`
  (720 x 1560) for the phone's, which stands upright over the whole picture blurred, as a lock screen;
- `desktop`, the computer's download: the PNG itself, every pixel as it was made (4K to 8K, 5 to
  18 MB; it holds no text or EXIF), and `phone` (9 by 19.5, up to 1440 x 3120, JPEG at 92 with every
  pixel's colour, about 0.5 MB), progressive so a slow phone draws it blurred first.

It writes the screen's list, `screens/wallpapers/wallpapers.json` (the CloudFront `base`, then each
wallpaper's files and the downloads' sizes), the link preview `assets/social/wallpapers.jpg` and the
home card's banners `assets/wallpapers/banner-<id>-<width>.webp` (960, 1600 and 2400 wide, 21 by 9,
each dark enough in its lower left for the words; the worker keeps none of them, as the wallpapers
they lead to never work offline). `tools/wallpapers/upload-wallpapers.js` puts
the files in S3 under `wallpapers/<id>/` with the storage's `putFile` (see File storage), the two
downloads as attachments (`downloadAs`), so a tap on Download saves the file, though a link's
`download` attribute is ignored for another site's file. CloudFront keeps every file a year, so a
changed picture goes up under its new hash, and the list names it. The worker leaves CloudFront's
files to the network, so the wallpapers are never saved for offline.

A tap on a tile opens a sheet (`WallpaperSheet.tsx`) with the picture cut for a phone or a computer
(the phone's first on a touch screen, `firstShape`), its kind and size and Download. The preview
(`WallpaperPreview.tsx`) has one size for both cuts, the computer's own 16 by 9 on a sheet with room
and square on a phone, so the sheet never changes size as they swap: the computer's cut fills it
edge to edge, and the phone's stands upright over the whole picture blurred, as a lock screen.
Switching fades one into the other by opacity and scale alone, each once its file is in, and the
other cut's file comes down only once a visitor switches to it
(`test/regression/bugs/wallpaper-sheet-height.test.js`). All, Day and Night filter the grid
(`mood`: a sun or a moon in the sky).

**Likes and downloads.** A heart in the sheet likes a wallpaper, and the sheet and each tile say how
many have, and how many times it was saved (`api/wallpapers/`: `wallpapers-client.js`,
`use-wallpaper-counts.ts`). The server keeps them in Postgres (`0005_wallpapers`):
`wallpaper_likes`, one row a visitor, keyed by the random id their browser makes at its first like
(`randomId`, kept in `preferences`), so a like sent twice counts once and taking it back takes back
only theirs, and `wallpaper_downloads`, a row for each Download tapped,
with its shape. `GET /api/wallpapers` answers `{ "wallpapers": { "<id>": { "likes", "downloads" } } }`
for each wallpaper with any; `POST /api/wallpapers/likes` takes `{ wallpaper, visitor, liked }` and
answers the wallpaper's likes, and `POST /api/wallpapers/downloads` takes `{ wallpaper, shape }` and
answers its downloads (`routes/wallpapers-api.js`). Each checks the wallpaper is one the list names
(`WALLPAPER_LIST`), comes only from the arcade's own pages, and holds back a burst from one address
(60 likes and 40 downloads in 10 minutes), as nothing proves a visitor or a download is real. A tap
shows at once and the server's count takes its place as it answers; a like that fails is taken back,
and the worker reads the counts from the network first, as it does the supporters. A like plays out
at the tap (`like-motion.js`, the Web Animations API on the arcade's tokens, so it never replays as
the sheet opens again): the heart pops as it fills, six little hearts fly out round it, a big white
heart pops up over the picture and floats away, and the count rolls up, or down for taking a like
back, which plays nothing else; with reduced motion none of it plays.

`arcade/test/integration/screens/wallpapers/wallpapers-page.test.js` holds the page to all this, and
`screens/home/home-wallpapers-banner.test.js` the banner.

## Game: Steel & Dust

Steel & Dust is two games: `games/steel-and-dust/` is the first, twelve missions and finished, and
`games/steel-and-dust-2/` the second, which new missions, art and engine work go into. The second
started as a copy of the first, as each game stands alone, and keeps its saves under names of its own
(`sd2_`, where the first has `sd_`). This section tells of the second; what it says of the split, the
menus, the fights and the first twelve missions holds for both.

**Released missions.** The second game holds missions still being made. `RELEASED`
(`src/data/missions/road.js`) names those players get, in the order they are fought: they are
numbered from 1, the last one ends the run, and a run saved on any other mission is dropped. A
mission keeps its slot (`src/data/missions/slots.js`), which saved runs hold and its boss's health
and its loot go by, so it plays as it does in the map tour. `openRoad` (`src/boot/open-road.js`) opens the released road before anything
else starts; the map tour (`dev/tour/`) frames the game with `?missions=all`, which opens every
mission. The board's rules in `game.json` count the released missions only. So a new mission joins at
the end of `MISSION_SPECS`: put in before a released one, it would move that one's slot, and open
saved runs on another road. One taken out leaves its slot in `EMPTY_SLOTS`, so those behind it keep
theirs.

**Finding weird spots in a scene.** The scene checker is a program of its own, in the pixel-ai-engine
repository beside this one; it reads pictures and data and writes marks. Here is what joins it to the
second game, all of it under `npm run dev` only:

- `dev/scan/` is a page that puts the real game at a fixed moment, stands the camera from wall to wall
  of each zone and gives each view as three pictures (`full`, `plain` with no people or air, `ground`),
  with what the mission's specs and the game's code say of it: solid blocks, the walk line, water and
  things. A ride between two zones is a zone of its own (`ride-3`), with `full` pictures only.
- `apps/server/src/dev/scan/` opens that page in Chrome without a window and writes the scan to
  `.scene-scans/<game>/<mission>/`, which git ignores: `npm run scene:scan -- phnomDa --zone 2`.
- `apps/server/src/dev/marks/` runs the checker and answers the map tour. The checker alone writes
  `marks.json`, as it also remembers what the user said of a mark for the scans to come. It is found
  beside this repository, or where `SCENE_CHECKER` says.
- The map tour draws the marks over the running game (`dev/tour/src/marks/`). "Check this zone" scans
  and checks the zone in view, "Fixed" and "It is fine" settle a mark, and a note (N) becomes one too.

**Looking at a boss frame by frame.** The boss lab (`dev/boss-lab/`, at
`games/steel-and-dust-2/dev/boss-lab/`) plays each move of a boss in the real game, one scene for
each case of it, and keeps every frame: a step forward or back, slow play, zoom, where a blow counts,
and all frames at once. A scene is data (`src/scenes/<boss>/`): where the boss and the heroes stand,
which keys are held when, and how long it lasts. "To change" writes a ticket with the frame's picture,
as the map tour's note does, so it needs `npm run dev`. Another boss needs a folder of scenes and a
line in `src/main.js`.

The game keeps a strict split:

| Folder        | Job                                                                    | May touch the DOM, canvas or audio? |
| ------------- | ---------------------------------------------------------------------- | ----------------------------------- |
| `src/data/`   | tuning tables: moves, weapons, enemies, missions                       | no                                  |
| `src/art/`    | sprite and scene colors (the only JS allowed to hold hex values)       | no                                  |
| `src/sim/`    | the 60 Hz simulation: one `game` object in, the same object changed    | no                                  |
| `src/render/` | draws a `game` onto a 2D canvas context it is given                    | canvas only                         |
| `src/audio/`  | synthesized sound and music, and the announcer's recorded calls        | Web Audio only                      |
| `src/input/`  | keyboard, gamepad and touch write into `game.input` (`packages/input`) | yes                                 |
| `src/ui/`     | menus, the hero carousel, settings, help, screen fit, full screen      | yes                                 |
| `src/main.js` | wires the pieces together and runs the fixed-step loop                 | yes                                 |

The menus stand on two layers shared by all of them, at the back of `#menus`: the Angkor painting
(`.menu-scene`) and one dim (`.menu-dim`). `menuBackdrop` (`src/ui/menus/menu-backdrop.js`) sets
both from the menu stack, so a change of menu fades the dim from one darkness to the next and keeps
the painting up from the title into Settings or the hero select; the menus themselves only cross-fade.
On that layer a canvas (`src/ui/screen/title-scene.js`, drawn by `src/render/title/`, effects in
`src/data/title-scene.js`, colors in `src/art/title-scene.js`) redraws the painting at its own pixel
size and brings the dusk to life: the moat's reflection ripples, the sun glows and throws rays, and
the roads' ambient effects drift through. It draws only while the painting is shown. Steel & Dust 2
stands before Ta Prohm at first light instead: beams fall through its canopy (`beams.js`), oil lamps
flicker (`lamps.js`), the leaves drip on the pool (`drips.js`) and the vines swing (`sway.js`).

A loading screen (`#loader` in `index.html`, `src/ui/loading/`, styles in `styles/loading*.css`) is
up from the first paint: Bokator runs along a naga balustrade before Angkor Wat at dusk, the stone
turning to gold behind him as files settle (its own art, in `assets/ui/loading/`, is preloaded first). The boot
(`src/boot/start-loading.js`) loads every image the menus draw (`src/data/ui-art.js` and each hero's
card strips) and the pixel font before the fighters' sprites, so no menu or popup shows art still on
its way; a file that fails counts as settled and a stalled boot gives up after a time limit. The
skins' own art (`SKIN_ART`, which only the Skins screen and a fight in that skin draw) comes with the
fighters' sprites, never holding the title. In play
the same screen covers a mission's road and the picked Shade while they load (`missionWait` in
`src/render/scene-loaded.js`), after a short grace so a cached road never flashes it. The hero select
shows each hero from card strips of one row (`cards` in `src/data/heroes.js`): a Shade's are the
sword row of its idle and win strips, cut out by `tools/pack_hero_strips.py` (`cutFrom`), and the
Khmer fighters' are drawn for them (`tools/hero_cards`).

Settings lists its sections (Sound, Gameplay, Screen, Touch controls, Training), and each opens its
rows on a screen of its own, the `section` menu, titled with the section's name: `SETTINGS_SECTIONS`
in `src/ui/settings/settings-schema.js` holds them, `settings-panel.js` draws the list and
`section-panel.js` one section's rows. Back from a section lands on Settings with that section still
highlighted, so a pad player goes on from where they were.

The menus and the HUD share one carved-sandstone kit in `assets/ui/` (see its README): nine-slice
frames for the hero cards, the settings panel and the HUD panels, which the HUD draws with
`src/render/nine-slice.js`.
The HUD sits along the top (`src/render/hud/top-bar.js`): the weapon box (icon, name and hits left)
with the lives in a small box under it, health over the ULT gauge beside it, the clock in the middle
(with the wave under it while the camera is locked on a zone), and the score and best combo flush
with the top right corner.
The boxes that change only now and then (the weapon, the lives, the score and the purse) are each
drawn once into a stamp of what they show (`src/render/hud/box-stamp.js`) and laid down with one
`drawImage` a frame; drawn part by part they took most of the HUD's time.

Chrome lets go of a drawn sprite's decoded pixels when it likes and decodes them again on its next
draw, which held a busy fight's frame for 50 to 80 ms. So each sprite the game loads is also made
into a bitmap that stays decoded, and the canvases the game draws on are handed that bitmap in
the image's place (`src/boot/decoded-images.js`, wired by `createGameView` in `src/boot/game-view.js`).
In Steel & Dust 2 only Chromium gets the bitmaps, and only for sprites, never for a road's own
pictures. Safari keeps its pictures decoded by itself; there each bitmap is a second copy in memory
that it turns to the screen's format draw after draw, and a road of two thousand pictures ran at two
frames a second and heated the phone.

The sheets of effects, props, boats and lake load as the game starts and stay (`loadSheets` in
`src/render/load-sheets.js`), but for those one road alone draws. `ROAD_SHEETS`
(`src/data/road-sheets.js`) names these by the road's theme: they load with that road, or once the
road before it is in, and are let go on every other (`src/render/road-sheets.js`), as Neak Pean's
alone are 13 MB of a phone's memory and Preah Khan's (its elephant and ox-carts, Krut and the dust of
its dry lake) 31 MB. The loading screen waits for the road's own, as it does for its raiders.

The touch controls are drawn by the touch pad (see Touch pad and skins) from a skin in
`src/data/skins/`: `classic` is the controls as they always stood, placing nothing, so
`styles/touch-buttons.css` places the buttons and the screen fit rests the stick
(`stage-layout.js`); `dusk` (`styles/skin-dusk.css`) is glass discs lit by the dusk sky over the
fight and a d-pad, each control hanging off a bottom corner; the five `clear-*` skins
(`clear.js`, `styles/skin-clear.css`) are one handheld of see-through plastic in Lotus, Ember,
Jade, Mekong and Smoke, its insides showing (a board, a gloss and keys painted by ChatGPT, one set
for every colour: the board and gloss blended in with a screen blend under each colour's tint, the
keys a little see-through so the plastic tints them, a held key swapping to its pressed art; see
`assets/skins/README.md`, `tools/clear_skin_art.py`),
the game in a bezel between two panels held sideways and at the top held upright, with the pause
plaque in its HUD (`pausePlace`, `framed`); each control carries its shell's colour class, as it
stands in the touch layer, not in the shell (`#shell`, behind the stage). The pixel skins
(`pixel.js`, `sandstone` and `retro`) are handhelds ChatGPT painted as pixel art, read back at the size they
were painted (`tools/pixel_skin/`) and drawn a whole pixel of the art at a time: `styles/skin-pixel.css`
lays each shell from long pieces anchored to the screen's edges, fading into each other in a
dither, from the art and colours its own stylesheet names (`styles/skin-sandstone.css`,
`styles/skin-retro.css`), a pill turned to the slant it was painted at. Every
handheld, Clear or pixel, frames the game and stands its controls on its panels as the others do
(`handheld.js`, `handheldSkin`), dressed in its own classes, and names the bezel its stylesheet
draws round the game's screen (`bezel`), which its controls stay off. A player picks the skin
(`skin`, one for both ways of holding the phone) on the Skins screen, which Settings' Skin and
layout row opens (`src/ui/skins/`, `styles/skin-picker.css`). `layoutOf` in `skins.js` gives the
game and the Skins screen the same layout, one object for each pick, as the touch pad keeps the pad
drawn for it: a copy of the touch layer over a light dim shows the skin looked at standing as it
will, held the way the phone is, at the player's Button size and opacity and with their own layout
of it (`preview-pad.js`), and a skin with a shell stands for real meanwhile (`layout.previewSkin`),
the stage in its frame, until Use or any way back (the panel's `leave`). ‹ ›, left and right, or a
swipe across the screen step through the skins, each sliding in from its side, and dots under the
name tell which of how many.

The same screen edits the controls where they stand: a press on one picks it (`layout-editor.js`
in `src/ui/layout/`) and a drag moves it at once (`layout-drag.js`), the one picked ringed and the
others stepped back, and the bar trades the skins' tools for that control's: its name (the next
control), its size, Round or Pill for a key the skin offers a pill for (its `pills`: a handheld's
DASH and ULT, and every key of a Clear one, `pillKeys`, each placed so that no mix of round keys and
pills touches or runs onto the bezel; `keyShapes`, each key round unless picked) and Done. Done,
Back, or a tap or a swipe beside the controls lets go of it; a swipe steps the skins only while no
control is picked, so a drag that misses its control never changes the skin. The keyboard and
gamepad reach the controls after the bar, and the tools of the one picked while it is. The skin,
its keys' shapes and every skin's layouts are one draft (`layout-draft.js`, a layout for each slot
such as `dusk:portrait`): Use saves them all and Cancel drops them all; Reset brings the skin held
this way back to its own layout.
Settings also sets the controls' opacity (`padOpacity`, `--pad-opacity`, never the pause
button's). The help and the first hints name the d-pad when one steers (`steersWithDpad`; the
screen fit marks `game.device` on each fit, which only the drawing reads).

A touch control answers the thumb as the arcade's buttons do: a press sinks it at once and lights
it, a ring pops out of it (the pad's `data-pulse`), and the release springs it back a touch past
full size; the stick's knob springs home when the thumb lets go, and a d-pad's arm sinks as the
thumb rolls onto it. Only size and opacity move, which the compositor runs without painting the
control again: with its colours eased too, a fight on a phone's CPU (4x slowed) lost frames, and
without them it plays as before (the same frame rate, frame times and main-thread work as 1.2.0,
measured over eight fights each). With reduced motion the controls only light up. Each press, and
each new way the stick or the d-pad turns, ticks the phone under the thumb (the `tap` cue,
Settings Vibration), shorter than a blow landing. `src/input/touch-actions.js` turns the pad's
inputs into `game.input`. The controls are moved and resized on the Skins screen (above). The
setting `buttonLayout` holds, for each skin, one layout per orientation, or none for the skin's
own: each control's centre (the five buttons and the stick or the d-pad) as fractions of the touch
layer and a size on top of Button size, checked on load by `sanitizeButtonLayout`
(`src/data/button-layout.js`), which takes a layout saved before there were skins as the classic
skin's.
Button size is the most the controls grow: each fit draws them at `padScaleOf` (`pad-scale.js`),
the player's size or as near it as the skin's own places have room for on that screen, every key
round and as a pill, 12 px apart and off a handheld's bezel, and sets `--btn` to it, which the
stage's frame and the stick's rest take too. Small and Medium fit every phone from 360 px wide;
Large grows a Clear skin's keys to 1.2 on a large phone and less on a smaller one, where at 1.2
JUMP stood on the d-pad held upright and HEAVY ran into ULT held sideways, and Dusk's d-pad, which
stood on HEAVY and DASH on a 360 px phone held upright even at Medium, steps back to clear them.
`screen-fit.js` draws and places the pad for the way the phone is held on every fit, and gives a
placed stick its zone, the half of the screen it stands on, widened to reach past its rim
(`stick-place.js` in the package); `layout.stickRest` gives the stick the centre it rests on.

`sim/` reaches the outside world only through `game.io` ports
(`sfx`, `announce`, `vibrate`, `saveRecords`, `saveHints`, `saveSettings`, `saveRun`, `saveLeaderboard`,
`setMuted`, `now` for the day a run ends, and `runStarted` for a run's online ticket), so it runs in
Node tests unchanged.

The hero's blows landing, the hero being hit, a knockout, an ultimate firing, a weapon or gem picked
up and a mission cleared each send a haptic cue through `vibrate` (`buzz` in `src/sim/fx/haptics.js`,
the cues in `src/data/haptics.js`). Each cue is written twice: a vibration pattern for a phone and
rumbles of a gamepad's two motors, longer since a pad's motors take a moment to spin up. The
ultimate's swells to full strength over its cut-in (`startUlt`) and ends before the first blow lands,
which would cut it short; `test/unit/data/haptics.test.js` holds it inside every hero's `intro`.
`src/platform/haptics.js` plays a cue in whatever the player used last (`ui.lastInput`), through
`packages/input/src/rumble.js`: the first
standard gamepad's `vibrationActuator` (Chrome, Edge and Safari on a Mac), or the phone's
`navigator.vibrate` (Android), and nothing under a keyboard or a mouse. A pad plays one effect at a
time, so each rumble of a cue starts when the last one ends, and a new cue cuts off the rest of the
one playing. Safari on iPhone and iPad can do neither, so Settings shows Vibration only where one of
them exists (`canVibrate`); turning it on plays a blow's cue as a taste.

### Two players

Every run, new or saved, starts on **Who plays?** (`src/ui/players/`): a box for each player, and
Start. It opens on Start, so one player only presses it once more. **Use a phone** in a box shows
the QR code there, in one box at a time (`seats.showing`), and the phone that joins is that player;
one that joins with no box open asks its player who they are. Every device shows the code, a phone,
a foldable and a tablet too, as any of them can be the screen others play on: the game never guesses
what a device is for from its size. One with a touch screen also offers to be a controller instead,
on the Join a game panel (`src/ui/phone/`).

A run for two puts a second hero, the partner, on the road beside the player, on one screen of one
game: both heroes run in the same 60 Hz simulation on one device, so there is no network between the
two players and nothing to wait for or to make up. Player 2 joins on Who plays? with a phone that
scans the code in their box, with START on a gamepad, or with the arrow-key half of the keyboard
(`PARTNER_KEY_ACTIONS` in `src/input/key-actions.js`); then each player picks a Shade on the hero
list, Player 1 first. Who holds what is the seats (`src/input/player-seats.js`), kept out of the
simulation. The pad that opened Who plays? is Player 1's, so its START starts the run; any other
gamepad's START joins as Player 2 (`src/input/seat-watch.js`). Every pad is read once a tick by one
reader (`src/input/gamepad.js`), as a phone pad hands over its taps once a read: the seat's pad
drives the partner, and the player takes the pad in the first seat, or else the first other pad.

`src/sim/coop/` holds what a run for two adds to the simulation: `game.coop` (the partner's Shade
and input), `game.partner` (a second fighter on the player's side, with its own `heroId` and
`input`) and the helpers every system asks instead of `game.player` (`heroes.js`). Each helper gives
the player alone when there is no partner, so a run for one plays and draws exactly as before and
the behavior lock holds unchanged.

- **Targets:** raiders, bosses and what they throw go for the nearest hero still fighting
  (`heroNear`); a hook, a gaze or a curse keeps the hero it was aimed at. The hero furthest along
  opens zones and calls waves (`leadHero`).
- **Screen:** the camera keeps the two heroes' middle in the centre, and the screen's edges hold each
  one in. The two heroes pass through each other (`separate.js`), so neither blocks the other. Between two roads the run is the player's: the partner steps off as it starts and back
  on beside the player after (`keepPartnerOnRoad`).
- **Shared:** the score, the purse, the combo, the ULT bar and the lives. A hero who falls with a
  life left gets straight back up on it, with no menu to stop the other's fight; with none left
  they stay down till the fight is won, and the run ends once no hero is standing
  (`coop/falls.js`). Loot and pickups go to whichever hero touches them.
- **Off the record:** a run for two is played in one sitting, from the first mission or from where a
  saved run is. It saves no run, asks for no online ticket and stays off the leaderboard, and leaves
  a saved run for one as it was.
- **Drawn:** each hero from their own Shade's strips (`draw-fighters.js`), both kept loaded
  (`keepPickedHeroes`), with P1 or P2 over their head in their Shade's spark and the partner's
  health in a small box under the player's (`partner-panel.js`).

### Online leaderboard

Steel & Dust posts its runs to the arcade's API (`src/online/`), by address from its page
(`../../api/leaderboard`), as its credits read the supporters; it shares no code with the arcade.

- **A ticket per run.** A run that starts from nothing (Play, Start from mission 1, Restart mission;
  not a training run) calls `game.io.runStarted` (`startPlay`), and `run-ticket.js` asks the server
  for a ticket (`POST api/leaderboard/tickets`) and keeps it in `localStorage` as `sd_ticket`. Only
  one run is saved at a time and each new run asks for a new ticket, so the ticket kept is always the
  saved run's, and a run picked up on a later visit can still post. Offline, the run plays on without
  one and stays off the online board. A late answer meant for a run since left is dropped.
- **Posting.** Once a run has ended (Game over or All clear) with a score, its menu offers Post score
  online while it holds a ticket, which opens the `post` panel (`src/ui/post/`, `styles/post.css`):
  the player's name, in Khmer or English, in a field that starts with the name last posted
  (`sd_name`), so a returning player posts with one press. The field takes the keys as the panel
  opens, or the first letters typed would move the menu; on touch it leaves the phone's keyboard
  down until it is tapped. While the player types, the keys go to the field, not the game or its
  menus (`input/keyboard.js`), and Escape still backs out; the page's guard against selecting text
  lets the field have a caret (`gesture-guards.js`). The name is kept as it is typed
  (`post-events.js`), so a redraw never loses it, and Send on the phone's keyboard, or Enter, posts
  it. `player-name.js` says what is wrong with a name (empty, too long, a letter it cannot hold)
  before sending it, with the server's limits, which a server test keeps equal; the words the
  server blocks are its own to know. Post sends the run (`score-body.js`: its time in whole seconds)
  with its ticket, which it then spends, and then its poster (see Sharing a run); the panel shows
  where it placed
  (`#3 this week · #18 all time`), the field keeps the name as posted, the Game over note says
  `Online #3 this week`, and Post becomes See the board. A refusal the server explains (a name it
  turns away, a run too old) is shown as it says it, and the ticket kept to try again. On a phone
  held sideways Post stands beside the field.
- **The board.** `online-board.js` holds what the menus show: the board is read as the panel opens
  (`GET api/leaderboard?game=steel-and-dust`), again only once it is 30 seconds old, a failed read
  after 10, and an answer redraws the open panel (`MenuController.redraw`). The runs are written into
  the page, so `read-board.js` keeps only those made of what the game knows (a name with no control
  character, a hero, mission and difficulty it has, a `YYYY-MM-DD` date), and every name, and the
  server's words on the post panel, is written as text (`lib/html.js`). A name in Khmer falls back to
  the phone's own Khmer face, as the pixel font has none.
- **The rules the server checks.** `game.json` names what a run can be under `leaderboard`: the
  heroes, each with the id and name the game gives it, how many missions there are, the
  difficulties' names, and the most points a second of play can earn (`maxPointsPerSecond`).
  `test/unit/data/catalog-entry.test.js` keeps them equal to the game's data, and the pace at three
  times the fastest recorded run's.

### Sharing a run

Share, on the Game over and All clear menus of a run with a score, shares a picture of it
(`src/ui/share/`): a 1200x630 card, the select screen's painting in whole pixels under a band of
night, the hero's first win frame in their own glow, and in the pixel font the game, the hero, the
score, how far the run got, its place this week once posted, and the arcade's address (colors in
`src/art/share-colors.js`). A share sheet opens only straight from a tap, so the card is drawn ahead,
600 ms after the menu comes in (`share.prepare`), and again once the run is posted. The phone's share
sheet gets the card and the words (`I reached mission 8 of Steel & Dust as Bokator with 48,210
points. Can you beat me?`) with the game's canonical address; a browser that shares only words shares
those, and one that cannot share at all saves the card.

A run posted online sends the board its own copy of the card (`board-poster.js`, drawn by
`card-canvas.js` as Share's is): the player's name, `by Dara`, in place of the rank, which would
soon be out of date there, in each size the board keeps (`src/online/poster-sizes.js`, which a
server test keeps equal to its own): the avatar, a 192 px square cut around the hero (`HERO_SPOT` in
`share-card.js`: right of the band's edge, from the floor up, which frames every hero's whole win
pose), and the card 640 wide as JPEG and 1200 wide as PNG. It is drawn and sent behind the note that
the run is posted, and one that fails is no loss: the run is on the board either way.

### Missions

The second game is twenty-five missions (`src/data/missions/specs/`), of which players get the released ones, each a road of its own with a painted theme,
a boss, the raiders that boss calls in, crate contents, its way in and its closing wall. A spec only lists its zones
and the raider kinds in each wave; `layoutMission` (`src/data/missions/layout.js`) turns that into
places on the road: zone walls, where each wave starts, crates, its way in and wall, and the mission's
length.

- A zone is one screen or several. On a single screen every wave comes as soon as the field is
  clear. In a wide zone the camera keeps scrolling with the hero, and each wave waits until the
  hero walks up to it with at most one raider left; the last wave of every zone is a lock wave that
  pins the camera to the screen it starts on (`src/sim/stage/zones.js`).
- `screenEdges` (`src/sim/fighters/arena-bounds.js`) is the part of the road a fight happens in: the
  locked screen, or what the camera shows of a wide zone. Raiders walk in from just past it.
- A wave in a spec may be an ambush instead (`dropIn`, `burrowIn`, `boatIn`, `hideIn` or `surfaceIn`,
  `src/data/missions/ambushes.js`;
  timings in `src/data/ambush.js`), whose raiders come in mid-screen (`src/sim/stage/ambush.js`).
  A drop waits overhead for `warn` ticks while its shadow gathers on the road, then falls with its
  weapon raised (the first frame of its attack strip) and lands striking, in a `dropSlam` that
  knocks a hero still on the spot away (`src/sim/hazards/drop-marks.js`), the soil puffing up in
  the road's own color. A raider whose type `dropsIn` (Phnom Kulen's Vine Raider) always comes this
  way, from any wave or call on any road (`spawnFromQueue` in `src/sim/stage/zones.js`), hanging from
  a rope drawn down from the top of the screen to its hand (`src/render/fighters/drop-rope.js`) on
  the strip its `dropStrip` names. What it waits on is the road's own painting:
  - Under a `canopy` (Old Grove, Bamboo Pass, Firefly Hollow: the painted trees overhead, their
    `trunks` and `stalks` held to the painting by `test/unit/data/canopy-trees.test.js`) it waits
    above the screen anywhere round the hero, and the trees round the spot sway: the boughs and all
    that hangs from them, easing still toward the patch's sides and down to the canopy's `foot`, in
    clear air below the vines, the trunks among them standing still; bamboo leans from far below,
    each stalk as one (`src/render/scene/canopy-rustle.js`, `canopy-columns.js`).
  - On a road with `perches` (`src/data/backdrops/<folder>.js`: spots in a repeating layer's own
    pixels, held to the painting by `test/unit/data/drop-perches.test.js`) it waits at the free
    place in sight nearest its spot (`src/sim/hazards/drop-perches.js`), its mark kept under it
    as the layer scrolls slower than the road. A crown hides one raider; a ledge stands as many as
    have `DROP.room`, spread from end to end; and none waits behind a hammer or a face tower
    standing on the road, nor drops under one. With no place free, the next raider waits its turn
    on the place soonest left, climbing on `DROP.turn` ticks after the last has leapt, so a lookout
    tower sends a wave down one after another (`src/sim/hazards/perch-turns.js`); with none in sight,
    or its place gone out of sight by its turn, it walks in as any raider does. In a
    `crown` (Pine Ridge's pines, Ember Woods' autumn trees, the strangler fig behind Angkor Wat's
    balustrade, wide enough to hide three) it hides in the thick of the leaves at
    `x, y`: only that crown sways, in its own layer, and as it lets go the crown's own pixels are
    laid back over it, so it drops out of the leaves (`src/render/scene/crown-cover.js`). On a
    `ledge` (the Raider Camp's lookout tower, the Iron Works' derrick girder and furnace roof, the
    Warden's tower walkways, the Bayon's lintel) it is drawn climbing up over the edge, clipped
    there, waiting, and crouching to spring (`src/render/fx/perched-raider.js`); behind a parapet
    the wall's own pixels from its `wall` line down are laid back over it, so it shows only
    between the merlons, and it springs up onto the wall to leap.
  - The trees move as a bough does under the raider's weight (`src/render/scene/bough-sway.js`):
    it sinks and settles, leans once as the raider shifts, dips and trembles as it gets ready, and
    springs up past rest as it lets go, whipping aside and dying away, eased all the way. Each part
    takes its share of that by how much it gives and moves by whole pixels: only once well past
    halfway to the next, never straight back, never more than a pixel a tick, so nothing
    staircases, tears or flickers (`held-sway.js`, played through from the drop's first tick, so
    a frame is the same however many were drawn; `sway-memory.js` only saves the replay). Where
    the trees of two raiders overlap, their motions add up before that rounding. The patch is laid
    in blocks of rows moved alike, the far plate still under them (`sway-patch.js`,
    `sway-blocks.js`, `layer-spans.js`); `test/integration/render/tree-sway.test.js` plays a wave
    on every road.
  - A phone draws all that every frame, so none of it is worked out twice: a bough's motion once a
    tick for every drop (`bough-sway.js`), a canopy's trunks and stalks once a road
    (`canopy-columns.js`), and how a patch's columns and rows share out the give once while it
    stays put on the screen (`sway-layout.js`, its blocks kept until a part of the trees moves). A
    still layer is laid back in as few pieces as the moved parts touching make, and the shadow in
    runs of pixels alike. Each of these only saves work: the pixels are the same as working it all
    out afresh (`test/unit/render/sway-patch.test.js`).
  - All of that is laid on the still screen with the shake sampled in, and before the air, so light
    shafts, motes and mist still pass in front. Leaves (the road's `ambient.leaves`, or a crown's
    `debris`) drift down and come to rest on the ground, a night road startles fireflies out of the
    branches, and a ledge knocks loose grit in its road's `debris` colors that bounces once and lies
    there (`src/sim/fx/canopy-fx.js`, `grit-fx.js`; from the seeded `fxRandom`, so they never change
    a fight; `src/sim/hazards/drop-styles.js` picks them by what the raider waits on). `rustle`,
    `branchSnap`, `gritTrickle`, `perchLeap`, `clank` and a thud go with it
    (`src/audio/live/ambush-sounds.js`).
  - The shadow multiplies what it lies on, column by column on the road as it is drawn or a deck
    (`floorUnderSky` in `src/render/scene/ground.js`), faint and wide as the raider settles,
    darkening as it gets ready and sharpening as it falls, until it is the raider's own shadow
    (`src/render/fx/drop-shadow.js`; the raider draws none of its own while it drops).

  Out of the sand (Sandstorm Pass, Mirage Temple), it digs in at a screen edge and its mound crawls
  after the hero, stops to shake, and bursts it up, throwing a hero who stayed on it
  (`src/sim/hazards/mounds.js`, the mound cut from the Scorpion Queen's burrow frames). Both are
  projectiles kept inside the screen until their raider is in the fight, and a zone counts a raider
  still waiting to ambush as standing, so it never moves on without it.

  Behind a cover (`hideIn(kinds, { cover, tell })`): a zone laid from a tile kit lists `covers`,
  `[offset, piece, { width, height, where }]` (`src/data/missions/covers-layout.js`), each drawn as
  the dressing piece it names and standing on the road as a box a blow can land on
  (`src/sim/hazards/covers.js`). The wave's first raider hides behind the cover at `cover` from the
  start of the road (`cover-waves.js`), not drawn, so his tell is seen from far off; the rest of
  the wave walk in, and he stands in the zone once his wave has come. His `tell` is data the
  mission gives: a dressing piece whose frames twitch (`twitch` ticks each) on the cover's top
  each `period`, where the cover's `tuft` puts it, two glints beside it while a hero is within
  `glintRange`, the road's leaves or grit (`burst`) as he goes, and a piece played once as he
  leaves (`flush`, `flushTicks` a frame, climbing `flushRise`: a bird taking off;
  `src/render/scene/cover-tells.js`); a tell that takes fright (`flees`) plays it as he gathers
  himself, before he leaps. A hero within `HIDE.reach` of the cover's middle makes him
  gather himself, the tell shaking, and `HIDE.ready` ticks later he vaults over the top at the hero
  and lands stabbing (`dropSlam`, `src/sim/hazards/cover-leap.js`); a blow, shot or shockwave on
  the cover before that knocks him out tumbling, to lie dazed. Once the rest of his wave is down he
  leaps out by himself `HIDE.alone` ticks later.

  Out of the water (`surfaceIn(kinds, spots)`, any wave of a zone with a flood or a `pool` moat): each
  raider whose type `dives` (Phnom Da's Reed Diver) waits under a reed at the wave's free spot nearest
  to the hero, or by him where the wave names none, and the rest walk in. The reed stands on the water
  from the start of the road where the spots are named (`src/render/fx/lurkers.js`); once the wave has
  come it bubbles for `SURFACE.warn` ticks, a fish leaps away `SURFACE.fish` ticks before the end, and
  he bursts up in a splash, over the edge of the floor, and lands striking on the footing on the hero's
  side (`src/sim/hazards/lurkers.js`, `water-spots.js`). The reed rides a flood as it rises; a blow on
  it brings him up early and dazed; and a raider whose spot has left the screen, or whose water has
  gone, walks in. Until he is over the edge the shot carries him and no fighter is in the water, so
  the water's own rules never take him.

- A wave may also have raiders who stand somewhere from the start (`standing`: [kind, offset] on the
  top of what is there, or [kind, offset, raise] on the first surface no higher). They are at their
  posts before the hero has the zone in view, watch him come and fight once their wave comes or a blow
  finds them; until then they count as nobody left in the zone (`src/sim/stage/posts.js`).

- A raider walks in from the side of the screen he is due from (`from` in a wave: 'left', 'right' or a
  list with one for each raider, else in turn). A mission may ask for more (`entersDry`, as Beng Mealea
  does): where water he cannot leap or a thorn fence that still stands lies between, he comes from the
  other side, and with water at both edges he starts on the bank beyond it
  (`src/sim/stage/entry-spots.js`). The decks of a lake may stand alone (`loneStones` in its zone): a
  raider left there comes down as the heroes' boat goes by (`src/sim/brains/enemy/left-behind.js`), so
  nobody stays where no hero can get at him. One who throws may walk and climb to where he has a throw
  (`throwersClimb` on the mission, `get-in-line.js`), and raiders hop over a fence of the road's with a
  way over it (`ownFloor`) that holds the hero (`stakes.js`, `stakes-hold.js`).

- A raider may have a trade of his own, a field of his type he follows before he climbs or fights
  (`src/sim/brains/enemy/own-ways.js`): Beng Mealea's pole raider goes over gaps and heroes
  (`vaults`), and its Span Breaker beats old spans in two from a bank at their end (`spanMove`,
  `src/sim/hazards/beaten-spans.js`). A fence whose picture says `thorns` pricks
  whoever is thrown into it (`thorn-pricks.js`), and a span whose picture says `lands` crashes down
  on dry ground, on whoever is under it (`dropped-spans.js`).

- A mission ends when its own boss falls (`isMissionBoss` in `src/sim/stage/mission.js`); a boss met
  earlier on its road is a mid-boss and only opens the road. The score, clock, continues, lives and
  ULT bar carry into the next mission (`enterNextMission`); the hero starts it fresh. A new run
  starts at the released road's first mission; there is no mission select.
- A run starts with five hearts (`START_HEARTS` in `src/data/player.js`) on the hero's panel
  (`src/render/hud/lives.js`). A heart is a life still to come, as a spare life is in an arcade, so
  a run has six lives (`START_LIVES`): the hearts and the one being played (`heartsLeft` in
  `src/sim/stage/lives.js`), and a hero with no hearts left plays on, on the last life. Every fall
  costs one (`loseLife` in `src/sim/stage/lives.js`)
  and nothing gives one back: not a continue, a restart of the mission or a new mission. While lives
  are left, a fallen hero continues where they fell, as any Shade: Continue opens the Shade list,
  and `continueAs` (`src/sim/stage/flow.js`) brings the hero back as the one picked, keeping the
  run. The fall with no hearts left is Game over: the defeat menu offers only Start from mission 1,
  a new run with five hearts, Post score online (while the run holds its ticket), Share, the
  Leaderboard and Quit.
- A run is saved as each mission starts (`saveCheckpoint`, `src/sim/stage/checkpoint.js`, kept in
  `localStorage` as `sd2_run`): the mission and what the run carries into it, the score, clock,
  continues, lives and ULT bar. Closing the game costs at most the mission being played, and never
  hands back the points scored on it; a fall saves the life it cost (`saveFall`). With a run saved,
  the title leads with Continue mission N, which sets that road up behind the Shade list
  (`resumeCheckpoint` in `src/sim/stage/flow.js`), and Play becomes New game, whose run replaces the
  save once it starts. A run ends at its last fall or at the All clear (`endRun`,
  `src/sim/stage/run-end.js`): its save is let go and, unless it scored nothing or ran with training
  tools, it goes on the leaderboard (`src/data/leaderboard.js`, `sd_leaderboard`), the ten best runs
  played on the device, with the Shade, how far it got, the difficulty, the clock and the day. The
  Leaderboard panel (`src/ui/leaderboard/`, `styles/leaderboard.css`) opens from the title, the Game
  over menu and the All clear screen and marks the run that just ended. A save or board read back
  from storage is checked first (`sanitizeSavedRun`, `sanitizeLeaderboard`): one it cannot use loads
  as no save and an empty board. The panel has three tabs: This week and All time, the arcade's
  online board (see Online leaderboard), and This device, the board above; it opens on This week,
  or on This device for a run that just ended unposted, or offline.
- A run that ended can be posted to the online board, and shared. See Online leaderboard and
  Sharing a run below.
- A mission ends and the next begins the way the arcade run-and-guns do it. A mission's title
  card (a `stamp` banner: "Mission 2" as it starts, "Mission complete" or "All clear" as its boss
  falls) stamps in a letter at a time (`src/render/hud/title-card.js`, the letters in
  `src/render/text/card-letter.js`, colors in `src/art/title-card.js`): each falls, strikes its
  place, bounces and cools from white to gold, then a band of light runs over the card. Under the
  clear card a pane of dark glass with a gold rim sums up the road's loot
  (`src/render/hud/mission-summary.js`, `summary-panel.js`, colors in `src/art/mission-summary.js`):
  each kind comes in with the sound of taking it and its count rolling up a climbing scale, then the
  purse's take rolls up in coins and lands on a chord (`src/sim/stage/summary-cues.js`, live sounds in
  `src/audio/live/summary-sounds.js`); its ticks are in `src/data/mission-summary.js`, and the clear
  (`CLEAR_TICKS`) is the card, the summary and the wipe. The walk on to the next mission is never
  seen: over the end of the clear screen a wave of diamonds burning at
  their edges sweeps night over the cleared road while the road breaks up into ever bigger blocks
  (`src/render/overlays/mission-wipe.js`, `mosaic.js`, timed by `wipe-timing.js`), and the next
  mission opens out of that night the same way over `REVEAL_FRAMES` drawn frames; the last mission
  stays lit behind the All clear. The ticks it all keeps to are in `src/data/mission-handoff.js`,
  and `src/sim/stage/handoff-cues.js` sends out the sounds on the same ticks: the announcer's call
  ("Mission one! Complete!" as the clear starts, "Mission two! Start!" as its card starts to
  fall), a `stamp` as each letter strikes, the `wipe` rushing in and the `reveal` as the next road
  opens. The calls are the game's one set of recorded sounds, since oscillators cannot say words:
  `assets/audio/announcer/`, two MP3s a mission, voiced by `tools/announcer_voice.py` (Kokoro's
  bm_george, pitched down, cut to the Neo Geo's 18.5 kHz and left to ring in a stone hall).
  `src/audio/announcer.js` loads a mission's calls and the next one's start as it is played, as its
  road does, and plays them through the effects bus; a call not yet in is skipped. A
  mission is drawn and its clock runs only once its painted road has loaded (`missionRoadLoaded`
  in `src/render/scene/backdrop.js`) and so have the picked Shade's strips (`sceneLoaded` in
  `src/render/scene-loaded.js`), so the hero is never drawn as the bare body; until then `main.js` holds the ticks and the screen shows
  `src/render/overlays/loading-screen.js`. Once a road is in, the next mission's road loads behind
  it, so the wait is usually over before the mission is. A file that fails to load still settles,
  and the plain road is drawn in its place.
- A mission waits for its enemies' sheets too, and only for those: every kind that can walk onto
  its road (`missionEnemyKinds` in `src/data/missions/mission-enemies.js`: its waves, mid-bosses
  and boss among them, its reinforcements, and a pack a boss howls in, a move's `packKind`). Once
  they are in, the next mission's load behind them, and as a mission starts every other enemy's
  sheet is let go (`keepMissionEnemies` in `src/render/fighters/enemy-sheets.js`), so a run holds
  one road's raiders and bosses and the next's, never the whole game's. A fighter whose sheet no
  road listed loads it the first time it is drawn and keeps it until the mission changes.
  `test/regression/bugs/enemy-sheets-per-mission.test.js` holds this, and the boss fights in
  `test/integration/sim/boss-long-run.test.js` check every raider a boss calls is on its road's list.
- The twelve missions are one road, painted end to end with PixelLab (Angkor Wat repainted with
  ChatGPT and turned into pixel art by `tools/painting_layers.py`): six forests from sunrise to
  night (Pine Ridge, Old Grove, Bamboo Pass, Raider Camp, Ember Woods, Firefly Hollow), then out of
  the woods into the desert from dawn to night: Sandstorm Pass (a red-rock canyon in a dawn
  sandstorm), Iron Works (the raiders' foundry at a smoggy midday), Mirage Temple (a half-buried sun
  temple at dusk) and Warden's Fortress (a blood-moon fortress), then out of that night into two
  temples: Angkor Wat at dawn and the Bayon at dusk, the finale, where the Bayon Guardian ends the
  game. A road
  (`src/data/backdrops/<folder>.js`) is layers in `assets/backdrops/<folder>/`: a far plate (wider
  than the view where it holds a sun or moon, so that shows once per screen) and a near strip that
  each tile sideways and scroll at their own share of the camera, and a layer drawn `once` at the
  start of the road, a piece of the road before it (the last trunk of the forest, the canyon mouth,
  the foundry's scaffold, the temple's broken obelisk), so each road walks on from the last
  (`src/render/scene/painted-backdrop.js`; a `once` layer stops drawing when it has scrolled away,
  and a layer that drifts no faster than the far plate keeps still in a screen shake). A road may
  also list `fronts`, layers that scroll faster than the camera and are drawn over the fight, after
  the world and its front air and before the foreground (the Bayon's canopy of fig roots); a road
  without them draws exactly as before. Each road's
  colors for its soil, grass (if any), the clumps in front of the fighters and its air are in
  `src/art/painted-themes/<folder>.js`; `scenePalette` works out the shades.
- A road's air moves on its own (`src/render/scene/ambient/`): mist, birds, leaves, motes, light
  shafts, fireflies, embers and smoke in the forests; a storm that swells and dies
  (`storm.js`) driving gusts, a dust veil, rolling plumes, a dust devil, vultures and tumbleweeds in
  the canyon; furnace glow, sparks, chimney plumes, steam, heat shimmer and ash at the iron works;
  mirage streaks, blue brazier fire, sand trickles, bats and drifting sand at the temple; torch
  flames, lightning and pennants at the fortress; light shafts from the rising sun, egrets, glints
  on the moat (`glints.js`), butterflies (`butterflies.js`), petals and incense smoke at Angkor Wat;
  bats, flames in the fire bowls, embers and fireflies at the Bayon; on Bokor the fog tide
  (`fog-tide.js`; its beat and billowed front in `fog-tide-shape.js`, its waves in
  `fog-tide-waves.js`), a bank of fog that rolls in from the screen's right edge over a share of the
  screen while its zone's listed wave is up and rolls back once its raiders are down; rain over one
  stretch of a zone only (`rain-span.js`, so it stops under a roof); and still water seen edge-on
  in front of the fighters (`water-strip.js`); on Koh Rong the open sea, a painted strip tiled
  along a zone in front of the fighters from a fixed waterline, so a body that falls between the
  decks sinks behind it, its surf running up the sand and back (`swash`, `sea-strip.js`), rings of
  light under the feet of whoever walks the wet ground (`glow-steps.js`), trails of light crossing
  under the water, a boat's wake only while the hero comes up to its wave (`near`,
  `sea-trails.js`) and the lighthouse's beam swinging round (`beam-sweep.js`); a painted light may
  breathe (`pulse`), go from one whole tone to the next (`tones`) or sit on a far plate (`parallax`, `light-sprites.js`). A hiding wave may name
  several covers (`cover: [a, b]`) and hides behind one of them, picked each play (`covers.js`), and
  any wave the ticks each raider comes in after the one before him (`gaps`, `zones.js`) and raiders
  who stand at their posts from before the zone comes into view (`standing`,
  `src/sim/stage/posts.js`);
  a cover that `stir`s shakes as its raider gathers himself, lets him rise from behind it and
  throws off its loose part (`sprung`, `cover-stir.js`). A grade may hand over to the next zone's
  over a longer stretch (`fadeOver`, `zone-grade.js`), and lay its sun round about a row (`sunAt`,
  `zone-sun.js`). Preah Khan's air is dust: devils far off (`far-devils.js`), the gust as the sim tells
  of it, a painted bank that rolls along the very footing the wind blows over (`gust-bank.js`,
  `wind-floors.js`) with wisps of sand and leaves over it (`sand-gust.js`), and its boss's storm at
  either end of the court (`fogTide` with `storm`: `storm-sides.js`, `storm-bank.js`, `storm-bursts.js`).
  Light a zone adds on (`lit`) is laid straight on the picture where two zones' airs fade into each
  other (`scene-air.js`).
  Bokor's ground fog, veil and sea of fog are no effect
  but plain drifting layers: fog painted on black turned to pale paint whose cover is its
  brightness (`concepts/stages/bokor/scripts/`). Each is worked out from the tick count and the
  camera alone, never `Math.random()`, so a replay draws the same frames. In front of the fighters
  lies the road's own foreground kind (`src/render/scene/foreground/`: ferns, scrub and bones, slag
  and chain, ruins, spikes).
- A road carries no loose props, since the painted strips dress it: the only pieces set on it
  (`src/data/missions/props-layout.js`, sprites in `assets/sprites/props/`) are what closes it
  (`endWall`) and its `entry`, standing behind the hero's start. Every road but Ta Prohm's and
  Preah Vihear's, whose wall the hero smashes (`Broken`), closes on a door (`src/data/doors.js`, made sprites in `src/data/door-sprites.js`): a building seen three-quarters on, steps up to a
  black doorway in its left wall that stands open, which the hero climbs into with no smash (`liftOn` in
  `src/sim/brains/player/doorway-steps.js` lifts it up the steps); the next road's entry is the same
  door turned round (`Out`). The Tonle Sap's stands on a bank past its boss's one screen (`roadPast`
  of its last zone): the camera goes on with the hero who runs out to it (`camera.js`). A road entered in another light lays its way in in its own: Bokor's in the mountain's mist and
  Phnom Da's under the flooded fields' grey sky (`entryInMist`, `MistOut`), Koh Rong's in the
  beach's dusk (`entryAtDusk`, `DuskOut`). `test/unit/data/props-layout.test.js` keeps every
  entry the last road's door plus `Out` or its gate plus `Broken`, but for the five roads that
  start at a door of their own: Koh Ker's rest house, the village gate of Banteay Srei at dawn, the
  Tonle Sap's gatehouse, Phnom Kulen's pickers' house and Ta Prohm's stone-face gate.
- The roads rise and fall: a zone's spec lists its `ground` as shapes from
  `src/data/missions/ground-shapes.js` (`mound`, `bank`, `ramp`, `terrace`, `ledge`, `stairs`,
  `dais` for temple steps walked up and down, and `contour` for any outline walked leg by leg) and
  its `platforms` (each road's own deck: plank trestles, scaffolds, iron catwalks, temple slabs,
  ramparts and the temples' sandstone lintels). Each zone's shape has a job: a high ground to fight from, a deck for the throwers, a
  hollow, gentle lock screens and level boss arenas. `layoutTerrain`
  (`src/data/missions/terrain.js`) turns them into a height for every pixel of the road and the
  platforms' tops, kept on `mission.terrain` and `game.terrain`; a road with no shapes has no
  height table at all and stays at `GROUND_Y`.
  `src/sim/stage/terrain.js` reads it (`groundAt`, `floorBelow`, `isWall`, `STEP_UP`): fighters walk
  slopes and steps up to 8px, taller rises are walls, platforms only catch what comes down onto them
  and down + jump drops through (`src/sim/fighters/terrain-motion.js`), and crates, pickups, bombs,
  fire, shockwaves and summons all use the floor where they are. Raiders use it too
  (`src/sim/brains/enemy/climb.js`, `hop.js`, `perch.js`): melee raiders hop up to the hero, drop
  off decks and hop walls in their way, and only swing at a hero on their own level; ranged raiders
  climb onto a nearby deck and throw down, their shots aimed by `src/sim/hazards/shot-aim.js`. On
  a mission with a `shotLook` in Steel & Dust 2 a fire pot and its fire wear strips of their own
  (`src/data/fx-sprites-road-shots.js`), the fire laid in tongues along the ledge, stair or water it
  burns on (`src/render/fx/patch-fire.js`, `shot-surface.js`), and with a `knifeLook` so does a thrown
  knife, and on one with a `rockLook` a thrown stone wears the road's own, with its shards and dust
  (`src/sim/hazards/boulders.js`). A mission with a `crew` (Neak Pean's `RIVER_CREW`) has raiders who
  come down to a hero under them (`come-down.js`), step out of each other's spot (`twins.js`), wait at
  the foot of a wall (`face-stop.js`) and, a diver, dive where deep water sweeps them off
  (`dive-again.js`); a zone with `keepsIn` holds its fights that far inside its end
  (`arena-bounds.js`, `come-in.js`).
  `test/unit/data/terrain-rules.test.js`
  keeps every road fair: level starts, zone walls and boss arenas, gentle lock screens, no wall over
  24px, platforms within jumping reach and every crate on level ground. The road is drawn from the
  backdrop's painted cross-section (`ground.png`) laid along the surface
  (`src/render/scene/terrain-ground.js`), and the decks from `assets/sprites/platforms/` with legs
  grown to the ground. A backdrop with `cliff: true` also loads `cliff.png` (about 12x64, the face
  of a step whose high ground is on the left, mirrored once on load for the other way): every sheer
  step is drawn with that face hung from its lip and cut off at the low ground, the high side's turf
  rounded over the shoulder and hanging a pixel past it, and a soft contact shadow at its foot
  (`src/render/scene/cliff-faces.js`). Only the drawing rounds the shoulder; fighters still stand
  on the sheer step. A raised road whose cross-section is too short to reach the bottom of the
  screen under its high steps gives its backdrop a `deep` body (`deep.png`, 216 tall): only the
  cross-section's rows above `deep.from` follow the surface, and under them the body is laid at the
  world's own rows, so every step stands on the same courses and earth down to the bottom of the
  screen (`src/render/scene/deep-ground.js`). A body built of courses (`deep.faces`) also loads
  `face.png` and `breach.png`, the ends of its courses where a step cuts through it and the two
  broken banks of a cut that runs on down out of sight, drawn at the same world rows.
  `tools/road_body.py` paints them from `ground.png`.
- A road may be built of tiles instead (Ta Prohm, `crossSection: false`): a zone names its kit
  (`tiles`), one atlas per kit (`kit-<name>.png`, 8 x 8 cells of 16 px: top, fill, deep, caps, faces,
  inner corners, under, hang, half treads, ledges, back walls), and `src/render/tiles/` lays the
  height table block by block from it: a cap where the ground drops beside a top, an inner corner
  where a taller face rises, faces down every exposed course, a half block for an 8 px tread, two
  courses of fill and deep below (`tile-ground.js`, a kit's `depthShade` darkening its depths). A
  zone's `blocks` (overhangs and ceilings, `solid` ones stopping a rising head, `ceilings.js`),
  `backs` (cave walls, with a painting of their own), `tile` decks and hand-set `dress` (on the
  ground, raised, on a deck, hanging, from the sky, or behind) are laid with it, and the whole
  stretch is drawn into a picture of its own (`tile-stretches.js`): a step of it a frame while it is
  still ahead (`road-ahead.js`), the rest at once if it comes into view first, and let go once it is
  far off or another mission is played (`laid-stretches.js`); lamps glow in the
  scene's halo, a face wakes with the zone's boss and monkeys bolt from a hero (`tile-bolting.js`).
  Decks drawn from a picture (`decks`: a root bridge, hanging stones that sink under a fighter) sit
  on their walk row (`tile-decks.js`); a deck with `top` stands at a rise of its own and a `solid` one
  is not dropped through. A gap open to the air (a moat `'air'`) shows the far scenery, or its own
  picture, and swallows a body without a splash. `test/unit/data/tile-road-rules.test.js` holds a
  tile road to its grid, its lock waves to level runs and its decks to a jump.
- A kit may also have a block tile (`blocks: true` on the kit, `block-<name>.png`; every zone of
  Bokor): one seamless tile of its wall, 32 high, in courses one 8 px cell tall that each start on a
  row of mortar, with every joint on a cell's first column (`src/render/tiles/block-sheet.js`). The
  ground and every block and `tile` deck are then laid from it in one pass on 8 px cells
  (`block-ground.js`): what is solid is read off the height table and the blocks (`solid-grid.js`),
  the tile is laid in world space under every solid cell, so the courses run on unbroken across
  steps and blocks, and every side of a cell that meets open air gets a 1 px line of the tile's own
  mortar, on the same grid as the mortar inside (a top or left one on the cell's first row or
  column, a bottom or right one on the first past it), so a step's edge runs on into the wall's
  courses without a 1 px jog. Every brick's corners are cut back a pixel, in the tile and wherever a
  side of the wall cuts a brick, and every corner the wall turns outward leaves its own pixel of the
  border out, so bricks and blocks read rounded (`block-border.js`). A lone block is the tile
  bordered all round; a wall is bordered only on its outside, with no doubled lines where cells
  meet. A kit whose tile never loads lays its own cells as before.
  `concepts/stages/bokor/scripts/bk_block_kit.py` paints each of Bokor's tiles in the colours of its
  kit's own atlas (bricks 16 px long, or slabs 32 px long in a 64 px tile), and
  `test/unit/data/bokor-block-kit.test.js` holds them to those colours, their mortar rows and every
  zone's edges to the 8 px cells. Ta Prohm's zones have one each, their stones 24 or 32 px
  long in courses of 16, cut with their caps and plants from pictures made in ChatGPT by
  `concepts/stages/ta-prohm/scripts/chatgpt_<zone>.py`.
- An autotile kit (`autotile: true`: Koh Ker, Phnom Da, Sambor Prei Kuk, Beng Mealea, Preah Khan,
  Banteay Chhmar, Phnom Banan,
  Banteay Srei at dawn)
  lays ground, blocks and `tile` decks as one grid of half blocks and picks each cell's piece from its
  neighbours (`auto-grid.js`, `auto-pieces.js`), so a cave, a step and a ledge come out of the same
  stone. A strip kit (`strip`, every zone of Phnom Da, Sambor Prei Kuk, Beng Mealea, Preah Khan,
  Banteay Chhmar, Phnom Banan and Banteay Srei at dawn)
  has clear rims: its material is one tile (`fill-<name>.png`) laid in the world's own pixels under
  them, its variants are painted runs taken by their place, and `fringe`
  hangs one strip (`fringe-<name>.png`) under every underside, growing in from open ends and stopping
  clear of a head (`strip-ground.js`, `strip-rims.js`, `strip-fringe.js`). A zone's `hollows`
  (`[from, to, underside's rise, floor's rise]`) end the ground's picture in the air, never the ground:
  the height table is as solid as ever, so `test/support/solid-picture.js` checks that nothing a
  fighter walks into looks open and nothing he walks through looks solid
  (`test/unit/data/hollow-rules.test.js`). Two materials, or two zones, meet in stones that reach into
  each other (`strip-joins.js`, `strip-neighbours.js`), a back wall ends in the ground or in a rim of
  its own, paler where it is fought against and dark in a hollow (`strip-backs.js`,
  `strip-back-shade.js`), and on a ride the ground goes on past the cut from the same strips
  (`src/render/ride/strip-seam.js`).
- A kit with a block tile may also have a cap (`caps: true`, `cap-<name>.png`; Chapel Heath's grass,
  the Terraces' cornice, the Roof's tiles): one row of 8 px cells, a middle laid in world
  space (32 long in Bokor's, 96 to 192 in Ta Prohm's), then 26 px of ends: a left, a right and a lone
  one, the two last a column wider as a right border lies past the wall
  (`src/render/tiles/block-cap.js`). Every open top is laid from it in place
  of the wall; an end paints its own outline (the tile's mortar in Bokor's, a darker line in Ta
  Prohm's) with a rounded outer corner, so only
  a ledge's underside is bordered, and a wall beside a capped top closes that joint as it would an
  open side, so a cap tucks into a brick end and never into half a brick (the cap lays the line of a
  joint on its left itself, as it is drawn after the wall there). A cap two cells tall (Heath's)
  carries a grass block on its second row, 9 wide and outlined all round, laid over every cell of an
  open side under the top, so the grass runs down the wall's edges, the stone beside it closed the
  same way. A kit whose cap never loads keeps the wall's own top.
  `concepts/stages/bokor/scripts/bk_cap_kit.py` paints the caps in the kit's colours, with a preview
  of steps, a ledge and a column laid by the same rules.
- A kit with a block tile may also end its courses in whole stones (`wholeEnds`: the same three, Ta
  Prohm's roof): where the wall ends, the last stone is narrowed to fit, or a sliver shared out with
  the stone before it, so no stone is cut through (`src/render/tiles/end-stones.js`).
- A kit with a block tile may name its bricks (`bricks`: how wide one is, how tall its course and
  where each course's joints start; Ta Prohm's Root Tunnels). A stone that shatters out of a ceiling
  laid from it is then that ceiling's own brick over it, cut from the tile joint to joint and shaded
  as deep ground, so it hangs as part of the wall (`src/render/scene/wall-brick.js`), and leaves
  a hole that shows the back wall behind it (`src/render/tiles/wall-holes.js`).
- At Phnom Da the rain blows out of the left (`lean`, `rain.js`), thickens as one walks (`feather`,
  `rain-span.js`) and spreads in rings where it meets the flood, a pool or a lake (`rain-rings.js`).
  Pictures play on their spot (`loops.js`), and one with a `fall` runs down for ever and ends in its
  foam on its floor or on the flood, wherever that stands (`falling-water.js`, `water-row.js`);
  ducks, a buffalo and drift swim on the same water, a brood behind its mother and none piling up
  where she turns (`swimmers.js`, `swim-path.js`). Air on the `road` plane lies over the road's tiles
  and under its lights and fighters, and goes with the ground on a ride (`road-air.js`). A bird
  among the dressing (`bolts` on a piece with `frames`) takes off as a hero comes near
  (`src/render/tiles/tile-taking-off.js`). A storm's edge may overtake the heroes (a `rainSpan` with a
  `parallax` under 0), a loop may ride on their boat (`aboard`), and swallows hunt low over the water
  (`swallows.js`). Air on the `near` plane drifts on the flood nearest the viewer, under the plants at
  the screen's foot. Where a floor gives way under the flood (a ride's carrier that is `sunk`), it
  stays under it till then, the water turning over it (`braces`), and the rock beside it comes out
  before the water from there outward (`opens`, `ride-opening.js`).
- A zone may be flooded (`flood`, Phnom Da). Its `levels` are the water's rises at the start and after
  each of its waves (`src/data/missions/floods.js`): a crest runs in from the left, and the water
  climbs behind it (`src/sim/hazards/flood-rise.js`, `flood-target.js`), never more than ankle-deep
  over a floor still to be fought on. Wading slows a fighter (`src/data/flood.js`); out of his depth a
  hero is set down on the nearest shore, a little hurt, and a raider is swept off (`flood.js`,
  `flood-shore.js`). A platform that `floats` rides the water, and one that `sinks` goes under a while
  after it is stood on (`flood-decks.js`); a gap has no water of its own there. On a road with no flood a
  platform that `bob`s lifts and sinks a pixel with the painted boat it is the deck of, in the same
  time (`src/data/bob.js`, `src/sim/hazards/bobbing-decks.js`), whoever and whatever lies on it with it. Where two flooded
  zones meet on foot the higher water runs down to the lower. `floodLevelAt`
  (`src/sim/stage/flood-level.js`) tells everything else where it stands, `src/render/scene/flood/`
  draws it before the road, over the feet of what stands in it, and
  `test/unit/data/flood-rules.test.js` holds every zone's levels to dry floors and to a way on no
  wider than a jump. The water has a look for each zone's `scene` (the theme's `floodLooks`): one
  picture, `fx/water-<look>.png`, with its strips and marks in it (`water-sheet.js`), and it turns
  into the next zone's as the sky does (`flood-looks.js`).
- Phnom Da's old canal is a `lake` crossed on a rope ferry (`boats: ['pdFerry']`, at a `speed` of its
  own and with no bow wave, `calm`; its `rope` hangs from its wheel to a landing's post, or falls off
  both into the water over a long stretch, `src/render/scene/ferry-rope.js`). The zone names its
  raiders' boats (`raiderBoat`: one, or the one from behind and the one from ahead, with their
  `crew`), and a wave its own (`boatIn`'s second argument); a list for either side is taken in turn by
  the boats that lie side by side. A boat's `roofs` are decks over its deck, sailing with it
  (`src/sim/hazards/boat-roofs.js`), and a poled boat left empty fills and goes down
  (`founder.js`). The zone names too the colour of what is thrown up (`wash`,
  `src/data/lake-washes.js`), what drifts down on it (`drift`) and how far its egrets are seen
  (`egrets`). Planks written `[middle, rise]` end to end are one bridge
  (`src/data/missions/planks-layout.js`): it is drawn as one and comes down place by place behind
  whoever walks it (`src/sim/hazards/bridge-planks.js`), and a gap marked `'onward'` sets whoever
  falls in it down on the far bank.
- Beng Mealea's moat is crossed the same way on a raft whose rope is light (`rope.slack`): it hangs
  in one bow, in inks of its own (`inks`), behind all that stands in the water (`behind`, drawn by
  `drawBehindDecks` in `boat-lanes.js`). Its raiders' dugouts are poled away in sight when they are
  left empty (`sailsOff`, `src/sim/hazards/sail-off.js`). A sprite that crosses the air on a round of
  its own (`sea-trails.js`) may beat its wings through `frames`, and a scene's layer may be thinned
  (`alpha`) or added as light (`blend`, `layer-laying.js`).
- A zone's scene may carry its own far plate (`plate`, cross-fading into the next zone's over the
  last half screen of its stretch, `zone-plates.js`; `lifts` has a storm far off make it a tone
  lighter now and then, `sky-lift.js`; with its boss down a `daybreak` changes it, to a plate of its own
  or by light alone, the sky lighter, `clearsUp`, and a low warm light, `lowLight`, `first-light.js`, as
  its rain thins out, `eases`, `daybreak.js`), its own air (`ambient`, drawn over its
  stretch alone, `scene-air.js`; a shaft may stand on the world, `world`, and glow, `fade`), a grade
  over the whole picture (`grade`: a multiply wash and a low sun along the right edge,
  `zone-grade.js`), and layers that `fade` with it, sink as the camera crosses the zone (`sinkY`),
  go with its flood (`floods`: a moored boat lifts, reeds go under, `layer-float.js`),
  stop at its wall (`inZone`), stand on it (`anchor: 'zone'`), give way within it (`fadeOut`,
  the camera's offset into the zone, `layer-share.js`) or come in on the way (`fadeIn`: a lamp lit as
  the storm darkens). Water painted in a plate runs in its
  own strips (`pours`, `plate-pours.js`). Its air may change as its boss turns
  (`phaseTwo`) and once he is down (`afterBoss`, with the lights that go out
  then in `daybreak`'s `quench`), and may play over the fronts (plane `over`, drawn
  only on a road where some zone has it). A road's painted light (`fx` in its backdrop, pictures
  in `fx/` on black turned clear) reaches its air as `sprites` (`ambient/fx-sprite.js`): added onto
  the picture or laid on with a dark edge; a bolt on a mast (`strike`), sheet lightning in a cloud
  (`cloudFlash`) and rain splashing on the walk line (`splashes`) draw with it, and with plain
  shapes where it is missing. Light that
  keeps its place may hang on something in the fight (`power`, `still-lights.js`): round painted lamps
  and lines (`softLights`), and the first stars (`firstStars`). A dressing piece may wake as a raider bursts out of cover
  (`wakes: 'flush'`, `src/render/tiles/tile-live.js`) instead of with the boss. Two zones' scenes meet half
  way along the road between them (300 pixels, or the second zone's `road`), or where the second says
  (`sceneFrom`). A scene may end on
  a line instead of fading into the next (`cutAt`, `zone-cut.js`): its plate and layers stop there
  and the next zone's start there, whole, behind something standing on the line (a layer drawn
  `once`, `uncut`). A scene may lay its own light over the raiders standing in its zone
  (`enemyTint`: a colour of the road's `tints` and its alpha, multiplied over each frame,
  `src/render/fighters/zone-tint.js`). A zone's `lights`
  (`src/render/lights/`) lay cones of daylight and washes of colour on its world behind the
  fighters, the dark cut where the cones fall.
- Water may stand at more than one height on a screen, as over the pools of Neak Pean: a zone's `flood`
  lists `basins` (`[from, to, level]`, the level a rise, one for the start and each wave, or `null` for
  a dry one; `src/data/missions/basins.js`, `src/sim/hazards/basins.js`), each held by walls, or by a
  sill it falls over to the water below. A road whose backdrop says `clearWater` shows what lies under
  the line, dimmer the deeper (`src/render/scene/clear-water/`). A pool that is waded through is as clear
  as its theme's `pool` colours say (`clear`, `veil`, `src/render/scene/pool-water.js`). A raider whose type `dives` waits in
  that water and bursts out of it (`surfaceIn(kinds, spots)`, `src/sim/hazards/lurkers.js`), and
  `test/integration/sim/neak-pean-ways.test.js` walks both ways, over and through, of every place there
  that has two.
- A zone may end in a ride instead of a road (`exit`, `src/data/missions/exits.js`): a `lift` or a
  floor that gives way (`fall`). Once the zone is cleared the camera holds its last screen and the
  exit lights up or starts to crumble (`src/sim/stage/exits.js`, the cue in
  `src/render/ride/exit-cue.js`); when every hero still fighting stands on it they go over to the next
  zone at once, where they stood on the screen (or on its `arriveAt` spot, drifting there on the
  way), and the ride (`ride.js`, `ride-motion.js`) only shows the way between: nothing fights, the
  clock waits and no one can be hurt. `src/render/ride/draw-ride.js` draws the zone left and the zone
  ahead each whole, shifted down (or up) the screen and cut to their own screen, the shaft's tall
  layers between them (`rides` in the backdrop data), the plates cross-fading, and the heroes on
  their carrier (a lift, or the slabs of the broken floor); `setLayer` takes the ride's offset. Past
  the cut a zone's ground runs on into the shaft: a kit with a block tile lays that same wall on and
  ends it in its slabs (`seam-blocks.js`), any other its cells, picked by their place in the masonry
  and never by their row of the screen, or they would change every tick (`seams.js`). After
  the ride the camera never looks back down the road it skipped (`roadFrom`) and holds still until
  the heroes walk off the spot they landed on. A lift may set them down over open air, on a deck
  left where it arrived (a deck whose picture is `ride: true` is drawn by the ride, as its carrier).
  Under open sky a ride may lay the arriving zone's kit underside along its cut (`underside`) and
  carry air of its own (`ambient`, `ride-air.js`); a fall may name its own picture of the hole it
  leaves (`hole`, raised `holeRise`, drawn `holeAlone` without the pit, opening over its first
  `holeOpens` ticks once the ground goes, `fall.js`), show the raiders who wait in the zone ahead on the
  way down (`waiting`, `zone-band.js`), name its picture of the shaft
  under it (`holeShaft`, `seams.js`), and leave the hole's daylight off (`holeLight: false`,
  `ride-life.js`), as a lift out into the open day lets the light that grows over the top of the screen
  pale before it lands (`daylight`, the shares of the ride it pales between); a lift may name the
  pictures of its opening (`opening`: `shaft`, `curb`), and a
  shaft layer may drift sideways (`drift`, pixels a tick, `shaft-life.js`). A lift may go `down`
  (Koh Rong's lamp lift), so its picture scrolls up as a fall's does (`rideDirection`). Once the
  boss is down the hero runs for the door by itself and jumps a raised deck in its way
  (`gate-run.js`). A lift may jam once on its way (`jolt`, a share of the ride, `ride.js`); its
  waiting cue may be a soft round glow (`cue: 'halo'`, `exit-cue.js`), and every cue's arrow is one
  outlined piece (`exit-arrow.js`); a hanging lift's rope may be a picture of its own, a strip one
  turn long repeated up from its knot (carrier `rope`, Ta Prohm's twisted root, `carrier.js`); a
  shaft layer's painted
  lamps glow as they pass (`lights`, `shaft.js`); and a ride down out of a cave onto the zone
  ahead draws that zone rising under the shaft's pictures, its far sky laid on over its top for
  the gaps of the cave's ragged lip (`arrivalSky`, `band-top.js`). A lift that `carriesOn` is the next
  zone's own: Sambor Prei Kuk's brick hoist stops at a gallery for a fight and goes on, so it is
  drawn there once, never twice (`exits.js`). Raiders may come aboard a lift
  (`fights`: at a share of the way it stops until they are beaten, `src/sim/stage/ride-fights.js`,
  the heroes held to its deck, the road's hazards asleep and a boss ahead not yet there); the deck may
  cross the screen only between two shares of the ride (`driftOver`), the zones turning with it
  (`panned`) and a shaft layer keeping with it (`drifts`) or hiding the line a zone's picture ends on
  (`join`); a carrier may sag as it braces (`braced`), and the fronts of the zone left may be shaken
  down out of sight first (`carryFronts: 'clear'`). A boss
  may wait for the heroes on his own ground (`bossWaitsAt`, `spawnWaiting`), and is seen there as a
  ride brings them up to him. On a zone with waves of its own he may be met from a place further back
  (`bossMetFrom`), the screen sliding on to his ground (`bossLocksAt`, its left edge), and where the gate
  stands past that ground the screen lets go of the heroes once he has been seen to fall
  (`roadGoesOn`, `src/sim/stage/road-goes-on.js`); his arena may let
  raiders out as he turns (`turnRaiders`, `src/sim/stage/boss-deck.js`) and raise its own dust (`dust`, a
  colour of `FX_COLORS`), and the first raider he calls may leap in onto boards over the road
  (`lookout`, `src/sim/stage/lookout.js`); a sea boss's stomped line comes up as water (`fxStyle: 'sea'`,
  `sea-spout.js`). Leaving a zone, on foot or by ride, sets the wave index back, so the next zone's
  hidden raiders wait for the hero.
- A zone may be open water (`lake`, `src/data/missions/lakes.js`), crossed on boats that sail by
  themselves (`boats`, `src/data/boats.js`), its raiders racing in on a boat of their own
  (`raiderBoat`, an engine boat unless the zone names another, as Sambor Prei Kuk's canoes, with
  their own wreck and `speed`). A boat that is hauled or paddled is `calm`: no spray, and a slow
  wake. The wake, the splashes, the birds and the fish are the Tonle Sap's unless the zone's water
  has its own (`wash`, Phnom Da's `silt`, Sambor Prei Kuk's `teal`). A road may have two lakes, each
  with its own convoy, and one may be `dry` (Preah Khan's baray): a bare bed, dust where the water
  was, crossed on a war elephant whose deck stands high over the road (`deck`) and who wades a pool on
  his way (`wallow`), with raiders after him on ox-carts and dust devils over the bed (`dustDevils`,
  `src/sim/hazards/deck-devils.js`).
- Roads of tiles have hazards of their own: blocks the roots let go once the lead hero passes their
  `trigger`, one that `stays` becoming a step (`falling-blocks.js`), timber props one blow knocks out
  from under their block (`timber-props.js`), fig roots that strike through the road while a zone's
  last wave fights (`rootStrikes`, `root-strikes.js`), wind that pushes whoever stands in the open to
  the right or the left (`wind`, `src/sim/stage/wind.js`; one that is `sparesFooting` lifts nobody up a
  wall, off a boat's deck or off his post), a boss's own gale over it (`gale.js`) and
  his dust front, which hides whoever stands in it (`src/sim/bosses/storm-front.js`), a ledge that
  gives way in a boss's second phase (`crumble`, `src/sim/hazards/crumbles.js`: its deck leaves the
  run's terrain and its stones fall), and things to fell (`topples`, `src/data/topples.js`,
  `src/sim/hazards/topples.js`): a tower, a pier or a dead tree held up by timber shores, or by its
  own trunk. One shore struck out makes it lean, the last brings it down on everyone under it
  (`topple-crush.js`), and one with a `deck` lies there as the way across from then on.
- A roped block may swing over the road from its wave on (`derricks`, `src/sim/hazards/derrick-swing.js`):
  it strikes whoever it comes at once a pass, and only hangs at its ends. Shallows with a `wade` hold back
  whoever walks in them (`src/sim/hazards/wading.js`), their water drawn half behind and half over the
  fighters. A zone's `slabs` with a `slabArt` are decks of the run's own over an open bay, which drop
  whoever stands on them to the floor below (`roof-slabs.js`): under a dive, a raider thrown on them or
  a hero who stays (`SLAB.holds`).
- A light may lead the heroes through a zone (`lure`, `src/sim/stage/lure.js`): it keeps ahead of the
  first of them who can still fight, in one eased motion (`lure-steer.js`), waits at its stops, behind the
  zone's pillars where one says so, and goes out by a wall. An ordinary raider who sees it may run
  (`src/sim/brains/enemy/spooked.js`), and at a stop made for that two always do. A zone's `lamps` burn low near it and, in a
  court (`lampsOut`), go out one by one; the lights and loops of a scene that name a `lamp` burn as it
  does (`src/sim/stage/lamps.js`, `src/render/scene/ambient/lamp-glow.js`).

Fighters are drawn from PixelLab sprite sheets in `assets/sprites/`: one folder of strips per playable
Shade (`src/data/heroes.js`; only the picked Shade's are kept, `keepPickedHero` in
`src/render/fighters/hero-sheets.js`, so another picked to go on as loads behind the loading screen
and the last one's are let go) and one sheet per enemy
(`src/data/enemies/enemy-sprites.js`). `src/sim/hero-animation.js` and `src/sim/enemy-animation.js`
pick the frame for a fighter's state; colors that belong to a Shade live in `src/art/hero-themes.js`.
An enemy's grid sheet (a row per strip, a cell per frame) is the source its art is drawn in, but a
cell is as big as the enemy's widest move and a browser keeps every pixel of a sheet it draws, so
the game loads each sheet packed: `tools/pack_enemy_sheets.py` cuts every frame to its paint with a
clear pixel round it, packs the pieces into `assets/sprites/enemies/packed/` in the sheet's own
palette and writes where each piece sat in its cell to `src/data/enemies/atlas/` (the 35 sheets
take 47 MB unpacked instead of 291 MB). A big figure whose limbs reach far says `bands`, so many rows
high, and each of its frames is cut across into bands, as one box round all of it holds more air than
paint. `drawEnemyFrame` lands each piece on the screen pixels its
cell put it on, its edges drawn in to whole screen pixels and a centre exactly between two sheet
pixels taking the first (`TIE_BREAK`). Run the tool again after changing a grid sheet:
`test/unit/data/enemy-atlas.test.js` checks every packed piece against its cell, and
`test/regression/bugs/enemy-sheet-memory.test.js` keeps the loaded sheets small. The Scorpion
Queen's grid sheet and her swarm's wasp are baked from ChatGPT images by `tools/queen_sheet/bake.py`
(the prompts and images are in `concepts/enemies/scorpion-queen/`); pack the sheets after it.
A Shade's strips are packed the same way (`tools/pack_hero_strips.py`, both tools on
`tools/sheet_packing.py`): each strip's packed copy sits in `packed/` beside it, in its own palette
or colors, and `src/data/hero-atlas/<shade>.js` holds each strip's frame height and pieces, a line
to a strip (the first seven heroes take 49 MB unpacked instead of 142 MB). A hero is drawn a sheet pixel
to a screen pixel, so its pieces land exactly where their frames did. Run the tool again after
changing or baking a strip:
`test/unit/data/hero-atlas.test.js` and `test/regression/bugs/hero-strip-memory.test.js` hold it.
The hero runs wherever it goes on foot (`src/sim/brains/player/run.js`): a held direction sets off
at a walk's pace and picks up to `RUN_SPEED`, and a ground dash held its way runs straight on, in the
hero's run strip, kicking dust up behind each stride and sounding a footstep with it
(`src/sim/fighters/motion-effects.js`; the `step` sound in `src/audio/bank/movement.js`, the bank's
lowest priority, so a footstep never takes a voice from another sound and is the first to go in a
crowded fight). A dash sounds as a swirl of air (`src/audio/bank/dashes.js`): two bands of noise
crossing like a phaser over a dark rush and a low whomp, a padded push-off under the ground dash.
Every part eases in and out (`swell` in `src/audio/synth/curves.js`, `rush` and `hush` in `air.js`)
and the hiss is rolled off its top, so it never clicks, rattles or hisses
(`test/regression/bugs/rough-dash.test.js`). Attacks
out of the run are the ones from a stand; jump is a long running leap.
A boss is drawn at its `scale` (`spriteSize` in `src/render/fighters/enemy-sprites.js`), two to
three times the hero's height, and its hit and hurt boxes grow with it; raiders are drawn at the
size of their sheets. Where a boss's effects leave its body (a mouth, eyes, a fist, the furnace in a
chest) is a `bodyPoint` (`src/sim/fighters/body-point.js`) given at scale 1 and grown with the
boss, so an effect leaves the same spot on its art at any size; a boss keeps its whole body on
screen (`arenaBounds`). Its body as drawn (`src/data/enemies/boss-bodies.js`) sets the hurt box a
hero's blows land on, mirrored as it turns, how far its shared swings reach (`swingBox`), and how
much of it others are kept off (`src/sim/fighters/separate.js`).
A Shade's `arsenal/` strips are baked from its sword strips by `tools/bake_hero_weapons.py`, which
also dresses the Moss, Firefly, Antler Spirit and Blue Shades and their ultimate in their element
(`tools/shade_fx/`: grove moss and spores, a firefly swarm, teal ghost fire, frost), drawn into the
pixels of every frame the way the Ember Shade's frames burn. A strip drawn for one weapon's row
alone, in `heroes/<id>/<weapon>/`, takes that row in place of the baked one: the Ember Shade's spear
moves, Bokator's bare-hand moves, and in the first game the Angkor Warrior's run and dash with his dav
gripped in his trailing fist. The two Khmer fighters' select cards play loops drawn for them, `card_pose.png` and
`card_idle.png`, cut from their sheets and lit by `tools/hero_cards/`.

Every hero sets out with their own weapon (`weapon` in `src/data/heroes.js`: the Shades' sword,
the Angkor Warrior's gold dav, a sword too, and Bokator's and Break Spin's fists), which never breaks
(`takeOwnWeapon` in `src/sim/fighters/loadout.js`, given by `resetRun` and again by `startPlay`,
since the road is set up before the hero is picked); a weapon picked up breaks after its hits and
leaves the hero their own again. A hero marked `keepsWeapon` (Break Spin, Red Storm, Thunder Master, Blue
Tiger, Night Viper, Blossom Ronin, and in Steel & Dust 2 the Angkor Warrior) takes up no other: a weapon he finds fills his ULT bar a little (`burnWeapon` in `src/sim/items/pickups.js`), his strips
have one row for every weapon (`stripRows`), and strips only he has are named in his `ownStrips`. Red
Storm and Thunder Master fight with the sword's moves, reshaped, but an `ownWeapon` gives the name and
the painted icon of the hook or the staff (`shownWeapon` in `src/data/weapons/own-weapon.js`), the
staff's says how it sounds too (`weaponOf` in `src/sim/fighters/loadout.js`). Blue Tiger fights with the
bare-hand moves, reshaped, and his `ownWeapon` is his nunchaku; Night Viper with the sword's, and hers
is her pair of short swords; Blossom Ronin with the sword's too, and his is his very long sword; the Angkor
Warrior's is his gold dav. All six need frames of a `frameWidth` of their own, and the cuts of the last two
sweep lower than their feet, so their frames leave a `footRoom` under them.

Each Shade fights in its own style and has its own ultimate:

- `src/data/styles/` turns every weapon's moves into a Shade's moves once, at load
  (`heroMoves(heroId, weaponId)`); `movesetOf(game, fighter)` hands the hero the chosen Shade's set.
  A Shade's own techniques (`src/data/styles/techniques/`) join every weapon's set unscaled, linked
  off the heavies' free light follow-ups (`technique-links.js`): `K J`, `K K J`, `K K K J`, `Air K J`.
- `src/sim/summons/` runs what a Shade calls up: thorns, fireflies, spirit stags, ice, flame
  pillars, the fire on a burning raider, the phoenix, the golden lion, in the first game the Angkor
  Warrior's carved soldiers, and one-shot bursts, kept in `game.summons`; the phoenix and the lion fly a list of points
  (`flight.js`), and a point may carry a hop, so the lion bounds to it in an arc and lands there. A carved soldier is drawn from the strips of the hero who raised it, carved in
  sandstone (the frame's own light and shade under the stone's color, a `relief` copy in
  `src/render/fighters/tint.js`), rising out of the ground behind the fighters
  (`src/render/fx/soldiers.js`, the carving itself in `carved.js`); a finisher's soldier thrusts
  once. The Angkor Warrior's ultimate leaves `hangingCut`s of gold on the raiders he cuts through
  (`src/sim/summons/hanging-cuts.js`, drawn by `src/render/fx/hanging-cuts.js`), riding them until
  they all land at once, and a shape of himself where he stopped after each cut, which swings with them
  and goes: in the first game a `carving` in sandstone (`carvings.js` in the same two folders), in Steel
  & Dust 2 a `lightCopy` in the pale gold of his `statue` inks (`light-copies.js`).
  What stands behind the fighters stands in the hero's light over the dimmed world in an ultimate.
  Bokator's ultimate leaves gold `echo`es of him where his rush lands each blow
  (`src/sim/summons/echoes.js`), drawn the same way from his strips in gold behind the fighters
  (`src/render/fx/echoes.js`); each strikes its raider again, holds the blow and, once woken, flares
  as a lion rises out of it. A burst may be marked `behind` to rise behind the fighters too. An
  ultimate frame may name its own weapon row (`[strip, frame, row]`), so he fights his whole ultimate
  bare-handed whatever he holds, and an ultimate marked `bareHanded` shows the hero bare-handed in
  its cut-in too. Break Spin's moves name the flames they throw (`fires`) and the burst where they land
  (`blow`, both `src/sim/summons/move-fires.js`), and `shadows` leaves `fireShadow`s of him
  (`src/sim/summons/fire-shadows.js`, drawn by `src/render/fx/fire-shadows.js`), which run in and
  strike his blow again. His ultimate has a `night` of its own, laid behind every fighter rather than
  over the raiders; where it is pitch dark, nothing in front of the fight is drawn (`isPitchDark` in
  `src/render/fighters/world-dims.js`), and its `sidePanel` is the face down the side of the screen in
  place of the cut-in's portrait (`src/render/overlays/ult-side-panel.js`). Red Storm's
  pulls are moves with a `reel`: the move that waits for whoever they hit, whose startup drags them in
  (`src/sim/fighters/reel.js`): a kick in Pull and Kick, and no blow at all in the two that cost no
  power (`src/data/styles/redstorm-pull.js`), so the player picks what follows. The camera stands still while he crosses the screen in his ultimate
  (`holdsScreen`), and while its cuts light up the night turns to his theme's `blackout` and the raiders
  to shapes of its `ink` (`src/sim/ultimates/black-out.js`, `raiderInk`). Thunder Master's ultimate throws nobody up once he
  has slammed them down: they lie flat until it ends (`src/sim/ultimates/throw-down.js`).
  He, Blue Tiger, Night Viper and Blossom Ronin go from raider to raider blow by blow: each lists its blows
  in its data, and `blow-list.js`, `blow-rush.js` and `keep-up.js` in `src/sim/ultimates/` time them, move
  the hero and hold the raiders in the air; `air-lift.js` has the lift, the climb and the drop that Blue
  Tiger and Night Viper share. She then stands in one place after another round the raiders in her storm of
  cuts, and he is on every side of them in turn, so the camera stands still for both (`blowRush.still`).
  He is `vanished` between the first petals and his first cut, so nobody draws him or his shadow, and his
  cherry tree is one burst `behind` the fighters, held as long as they hang there
  (`src/sim/ultimates/silent-blossom.js`). A move's signature
  (`thorns`, `fireflies`, `stags`, `pillars`, `lions`, `soldiers`, and the name call-out of a
  `technique`) fires on its first active frame; a style's `weapons` patch marks every move of one
  weapon (the Ember Shade's spear moves all carry `feathers`, a burst where each hit lands); what a landed move leaves on the raider is in
  `src/sim/combat/afflict.js`: `freeze` encases it (`src/sim/combat/freeze.js`), `shatters` breaks
  that ice at once, and `burn` sets it alight, losing a little health every so often without
  flinching (`src/sim/summons/burn.js`).
- `src/sim/ultimates/` holds one timeline per Shade, picked by `game.settings.hero`; the numbers are in
  `src/data/ultimates/`. The effect strips are in `assets/sprites/fx/` (`src/data/fx-sprites.js`).
  The first game's Angkor Warrior ends his with a chop after a leap (`temple-leap.js`), which sends his
  sweep along the road both ways (`blade-wave.js`): a burst with a `flight` (`src/sim/summons/bursts.js`),
  which strikes each raider as it reaches it. In Steel & Dust 2 he turns over in the air instead, his
  blade striking on every turn (`wheel-leap.js`), and light springs out of the road where he lands
  (`light-road.js`).
- Light fills the ULT bar and Heavy spends it (`src/sim/combat/ult-bar.js`). The bar holds two
  ultimates (`ULT_MAX`); a ULT spends one (`ULT_FULL`). Only the hero's own light blows fill it
  (`meterForHit`: not heavies, ultimates, or the summons and shots they leave), and so do blows
  the hero takes. Every heavy move (`isHeavyMove`, `src/data/moves/heavy-moves.js`) pays the
  difficulty's `heavyCost`; the player brains start moves through `src/sim/brains/player/heavy-gate.js`,
  which refuses a heavy, or a charge, the bar cannot pay for, with a fizzle, "No power", the
  `heavyBar` hint and a red blink of the gauge (`src/render/hud/ult-gauge.js`, drawn in two halves);
  the touch HEAVY button greys out (`empty`). A heavy let go out of a charge always comes out.
- Each Shade's heavy is dressed by a kit of its own, run by `src/sim/fx/heavy-feel.js` on every
  tick of a hero's heavy: `windup` and its charge sound as it starts, `gather` over the wind-up,
  `release` (and a lunge, unless the move moves on its own) as it strikes, `trail` while it is
  active, and `impact` on each blow that lands (from `showImpact`); afterimages in the Shade's
  trail color run from just before the strike to just after. A Shade's heavy is five files named
  after it: `src/art/heavy-fx/` (its glow, flash, trail and mote colors), `src/data/heavy-feel/`
  (lean, lunge, afterimages), `src/sim/fx/heavy/` (the kit and its own particle kinds, which
  `update-effects.js` moves), `src/render/fx/heavy/` (those kinds' drawing and layers under and
  over the hero, through `src/render/fighters/heavy-glow.js`) and `src/audio/live/heavy/`
  (its sounds, which its `index.js` sends out louder than the event sounds, the charge about
  12 dB, as they play under the swing and the music), and its own effect strips, if it has any, in `src/data/heavy-fx-sprites/` (joined to
  `FX_SPRITES`, played with `addBurst`; `test/unit/data/heavy-fx-sprites.test.js` checks each strip's size
  and keeps it to 32 colors); each folder's `index.js` gathers them all. The wind-up glow (dim, full, then hot
  as it strikes) and the lean are drawn only (`heavy-glow.js`), so a heavy reaches as far as ever.
  A kit draws its randomness from `fxRandom` (`src/sim/fx/fx-random.js`), a seeded stream of the
  game's own, never `Math.random`, so dressing a heavy never changes how a fight goes;
  `test/unit/sim/heavy-kits.test.js` and `test/integration/sim/heavy-feel.test.js` hold every kit
  to this contract.
- A hero may have a trail of his own (`src/data/fight-trails/`, Bokator and the Angkor Warrior): for
  each move by id, a painted `sweep` behind the limb that strikes, `shadows` of his body recoloured in
  the metal of his heavy art's `statue` inks, and a `burst` where the blow lands; `dash` spaces those
  of his dash, and `untilSkid` in it leaves none as he brakes. A hero who fights with every weapon names it by the strip a move is drawn with
  (`strips`), which the weapons share, and by id only where a move differs (`move-trail.js`). He then
  leaves none of the plain echoes and none of the heavy ones. `src/sim/fighters/fight-trail.js` runs
  it and `src/render/fighters/sweeps.js` and `afterimages.js` draw it. It lives on the fighter and not
  in `game.summons`, strikes nothing and draws no random number, so the recorded fights stay as they
  are; `bokator-trail.test.js` and `angkor-trail.test.js` in `test/integration/sim/` hold it to that.

Bosses are moving from one shared brain to a kit each (the plan for all twelve is in
`docs/boss-kits.md`). A boss without a kit swipes, slams and charges (`src/sim/brains/enemy/boss.js`).
A boss with one (`src/data/enemies/boss-kits/`) is run by `src/sim/brains/enemy/boss-kit.js`: it moves
its own way (`boss-movement.js`: Gravel Khan's `duelist` backs off, closes and feints; the Rust
Colossus's `bulldozer` walks in and never steps back; Ironhorn's `bull` keeps room to run; the Cobra
Matriarch's `slither` keeps the middle distance; the Scorpion Queen's `scuttle` darts to and fro at
the edge of her sting's reach; the Gnoll Packlord's `packHunter` darts in and out; the Storm Djinn's
`floater` drifts at the edge of his reach and, crowded, whirls away across the arena; the Furnace
Knight's `juggernaut` walks in, never backs off and vents steam; the Sand Pharaoh's `illusionist`
glides at the middle distance and, crowded, steps out of the sand at the far end; the Naga Raja's
`glider` glides in bursts at the middle distance and glides back from a hero who crowds her; the
Bayon Guardian's `colossus` stomps in, never steps back, and shakes the road at each footfall,
`src/sim/bosses/stomp.js`; the Warden Ox's `warden` comes on in measured strides and never gives
ground; the Lion Pair's Watcher is a `stalker`, `stalker.js`: it paces to and fro at the edge of its pounce and
stops to watch; Krut's `soar`, `soar.js`, drifts round the hero on the wing), swings its
`close` moves in reach, picks its `skills` by range, chance and cooldown, and on its own road (never as
a mid-boss) looses its `ultimate` below a share of its health, again every so often. Below half
health its `phaseTwo` moves quicker, shortens the cooldowns, may chain a skill and may `swap` one for
a stronger one, and its `opener` (the Bayon Guardian's crumbling) plays once as it crosses the line.
A `greeting` in its kit is the one move it opens the fight with; a move that strikes nobody is `calm`
and gives no red warning, and one that is `sheltered` stops at a stone between it and its target, its
lane marked only as far (`src/sim/combat/shelter.js`, `src/sim/bosses/yeak-cues.js`).
Its moves live with the other enemy moves (`src/data/enemies/moves/khan-moves.js`,
`colossus-moves.js`, `ironhorn-moves.js`, `cobra-moves.js`, `queen-moves.js`, `gnoll-moves.js`,
`djinn-moves.js`, `furnace-moves.js`, `pharaoh-moves.js`, `naga-moves.js`, `guardian-moves.js`) and each plays a strip of its name (or the one its `strip` names) in its sheet on
its own timeline (`frameAt`, the tick each frame starts on; `loopFrames`, a run of frames looped
while the move is active, for a rush or a daze; `frameOrder`, the strip's frame each step shows,
where a strip plays back on itself or skips a frame). A rush that meets the arena's wall turns into the
move its `wallNext` names (`src/sim/bosses/wall-hit.js`): Ironhorn is left dazed when his Horn Rush
misses, and his Stampede turns and runs back twice; every wall hit bursts and knocks a bamboo stalk
into the arena (`src/sim/hazards/bamboo.js`), unless the turn is `soft`, as the Gnoll's five frenzy
lunges are. What a move does at
set ticks is in `src/sim/bosses/move-cues.js` (a later road's boss keeps its cues in a file of its own,
listed in `road-cues.js`): the sword `glint` (a burst), the ultimate's call-out
(`announce.js`), the war `horn` that calls the road's raiders (`war-horn.js`), the `crescents`, waves
that skim the road (`src/sim/hazards/crescents.js`), the lobbed `boulder` and the landslide's
`rockfall` (`src/sim/hazards/boulders.js`, `src/sim/bosses/rockfall.js`: a boulder breaks where it lands,
a lobbed one into shards that skid both ways), the `stars` round a dazed head, the `spikes` that burst up in a row under cracks in the
road (`src/sim/hazards/spikes.js`; a shot's `armed` rule lets a spike strike only while it stands) and
the `quakes`, shockwaves of the ground pounded, the venom `globs` that arc onto marked spots and
spread into puddles burning whoever stands in them (`src/sim/hazards/venom-globs.js`), and the
Cobra's `gaze` (`src/sim/bosses/hypnotic-gaze.js`): a hero facing her when her eyes flash is held
still for her lunge, which stops where it bites (`stopOnHit`). The Scorpion Queen's burrow
(`src/sim/bosses/burrow.js`) sinks her `underground` (no hurt box, no shove, no shadow: `isOutOfReach`
in `src/sim/combat/boxes.js`, which also covers a move's `vanish`), her mound `tunnel`s after the hero, stops (a `rumble` only sprays
sand) and turns into the move its `then` names, the `emerge` that `erupts` up under the hero; her
Tail Sting leaves `poison` (`src/sim/summons/poison.js`), which bites a little at a time and never
takes the last of a life; her Hive Swarm's `swarm` sends wasps across the screen, low or high, each
waiting at the edge while its lane is marked (`src/sim/hazards/wasps.js`). The Gnoll Packlord's
`howls` ring out and call hounds in from both sides; his Leaping Maul (`leapAt`) springs onto the
spot the hero stands on, marked on the ground till he lands (`src/sim/hazards/pounce-mark.js`), and
his Blood Frenzy lunges trail red from his eyes, leave red afterimages (a move's `ghost`) and feed
him on each hit (`heals`; all in `src/sim/bosses/pack-hunt.js`). The Storm Djinn's Thunder Fist
looses a `thunderBolt` that dives from his fist to run along the floor (`src/sim/hazards/thunder-bolts.js`);
his `devils` drift after the hero, pull a hero on the ground in and throw them high
(`src/sim/hazards/dust-devils.js`); his Eye of the Storm's `storm` marks waves of spots round the
hero and then one great one, each struck by lightning that whites out the screen
(`src/sim/bosses/eye-of-storm.js`, `src/sim/hazards/storm-strikes.js`; their rules in
`storm-rules.js`). The Furnace Knight's Fire Flail sets a row of `blaze`s burning on the road
(`src/sim/hazards/blazes.js`), his Slag Pot arcs onto a marked spot and breaks into a lava pool
(`slag-pots.js`), and his Meltdown roars, then looses `lances` of flame from his chest that dive
to a hero's waist and run level (`flame-lances.js`, `src/sim/bosses/furnace.js`) and goes on, through `then`, into a move that is
`exposed`: an exposed boss takes double damage and every hit where it stands, staying in its move
(`src/sim/combat/apply-hit.js`); burning ground and lava are `groundOnly`, burning only feet on the
ground (`src/sim/hazards/shot-hits.js`; their rules in `forge-rules.js`). The Sand Pharaoh's
`mirages` are copies of him kept on the boss (`src/sim/bosses/mirage.js`, `mirage-run.js`): they
step out of the sand with him, move as he moves, fire `mirageBolt`s in phase two
(`src/sim/hazards/mirage-bolts.js`) and pop at one blow, as the jars break
(`src/sim/bosses/pharaoh-targets.js`, called where blows and the hero's shots break crates); his
`blink` steps him out at the far end, his `scarabs` crawl along the floor (`scarabs.js`), and his
`curse` (`src/sim/bosses/sun-curse.js`) raises three canopic jars (`canopic-jars.js`) and hangs the
sun's eye over the hero (`curse-marks.js`): every jar broken in time sends him into `sunBroken`,
reeling, and a jar left standing at `releaseAt` brings the sunfall down on the hero (rules in
`temple-rules.js`). The Naga Raja's coil crashes in a `splash` (`src/sim/bosses/naga.js`), her
`tides` roll along the floor from the front of her coil (`src/sim/hazards/tides.js`), each out of
a crash of its own (in phase two she rises and crashes again for the second), her Seven
Heads' `heads` each spit a water naga that takes shape just ahead of its mouth while its lane is
marked and dives to it, low or high (`naga-bolts.js`), and her Rainbow Naga gathers the rainbow in
her hand, sends a spirit naga sweeping the floor from each side and marks the spot a serpent of water bursts up out
of (`spirit-nagas.js`; their rules in `moat-rules.js`). The Bayon Guardian's cues are gathered in
`src/sim/bosses/bayon-cues.js`: his `gaze` marks the ground under the hero, and either side of it in
phase two, and a gold pillar bursts there that leaves the hero `stoned`, slowed to under half pace
for a while (`src/sim/hazards/gaze-pillars.js`, `src/sim/summons/stone-skin.js`, through
`afflict.js`); his `roots` burst along the floor and then under the hero (`fig-roots.js`); his
`faces` rise at the screen's edges in turn and breathe a beam at a hero's waist across most of the
arena (`stone-faces.js`); and his crumble falls to rubble out of reach and reforms him `glowing`
(`src/sim/bosses/crumble.js`; rules in `bayon-rules.js`). The Warden Ox's `hook` (`src/sim/hazards/chain-hook.js`, `chain-pull.js`)
flies at the hero's waist (jump it), drags a hero it catches to where his chop lands and lets go as he raises
the hammer (the chain runs from the fist of the frame he is drawn on, `chain-fist.js`, and a held
hook's ring never sits behind it); his `guard` (`src/sim/bosses/guard-counter.js`) turns every blow from the front as a block
would, but a parry: the striker reels and he answers with `guardStrike`; his Executioner's Round
spins him with a red `whirl` that follows his body (a burst with `follow`, `src/sim/summons/bursts.js`)
and ends in a `cleave` (`src/sim/bosses/executioner.js`) whose crack runs off both ways at a steady
pace, each running end a `rift` read from the same reach as the drawn fissure (`rifts.js`; rules in
`warden-rules.js`). Sambor Prei Kuk's Rope Hauler throws the same hook on his rope, its look, its
bite and its sound his own (`hook` on his type), or tugs loose brick down over a hero with it
(`block-hook.js`). A beast's beats are in
`src/sim/bosses/beast-cues.js`: rings out of its open jaws as it roars (`roar`, with a word over the
hero before), a drop onto the spot marked under the hero from where it waits over him (`skyDive`), and
a heavy landing (`landing`). The Lion Pair of Sambor Prei Kuk is a
boss of two bodies: the leader's type names its `twin`, whose health is the leader's own
(`src/sim/bosses/pair.js`), so either lion wounds the one bar and the last blow on either ends the
fight. One mind directs the two (`pair-director.js`, `pair-plan.js`, `pair-orders.js`): above half
health one is stone while the other fights, below it both are awake, never two winding up at one hero
but in what they do together (a crossing pounce, a roar as the other drops off its `perch`). A move is
`asStone` while no blow reaches it (`stone.js`): blows ring off, and aim, fireflies and ultimates
pass it over. An ultimate's blow that finds everyone is halved between the two, one dealt to a raider
at a time (`inTurn`) is not. A boss that `rests` is never broken: both walk home and sit down as
stone (`pair-home.js`). Their zone's `pair` lays the plinths and the perch, and `bossWakes` lets them
sleep on for that many ticks; the shores of the zone's piers hold until two seconds after that (`KEPT`,
`src/data/topples.js`), so no pier is spent before its use is seen. They are all projectiles,
drawn from the `fx/` strips (`src/render/fx/rock-hazards.js`, `venom-hazards.js`,
`wasp-hazards.js`, `storm-hazards.js`, `forge-hazards.js`, `temple-hazards.js`, `moat-hazards.js`,
`bayon-hazards.js`, `stone-face-draw.js`, `warden-hazards.js`, gathered in
`boss-hazards.js`; the lions' roar and the shadow of the one on its perch are drawn in code,
`sambor-hazards.js`; the copies are drawn with the boss in `src/render/fighters/mirages.js`); a
puddle, a lava pool, a jar or a stone face, standing on the
road, is drawn under the fighters' feet, and so is the mark of a lightning strike, while the strike
itself is drawn over them. The Bayon Guardian's light is drawn in code, a screen pixel at a time
(`fine-pixels.js`, its stars and halos in `light-star.js`): the gaze's ray and the flares at his
eyes and where it lands (`gaze-ray.js`, `gaze-flares.js`), the ring of runes it marks and the
pillar's shock ring (`rune-ring.js`, `pillar-burst.js`), the crack a root opens in the road
(`root-crack.js` along `crack-path.js`; a root whose strip has `tell: 'heave'` lifts the paving
instead, `root-heave.js`), and a face's beam (`face-beam.js`, `beam-flares.js`) and
the light it gathers first (`mouth-gather.js`), which is drawn over the fighters and over his
ultimate's dim. His footfalls' dust, the light of his reforming, and once reformed his gold rim
and the motes rising off him are drawn with his sprite (`src/render/fighters/guardian-light.js`).
Every boss and everything it leaves lands on the screen's pixel grid: a boss's frame and an
effect's frame grown with a boss have their edges cut to whole screen pixels (`snap` in
`fine-pixels.js`, `onScreenPixels` in `fx-sheets.js`), and a strip laid along a slant (the Furnace
Knight's flame lances, the Warden Ox's chain and flying hook) is never rotated but stepped down the
slope a column of screen pixels at a time (`slanted-frame.js`).
While an ultimate
gathers and plays the world dims behind the boss in its own color (`src/render/fighters/boss-ultimate.js`,
colors in `src/art/boss-colors.js`), a rush or wave marks its lane on the ground, and a boulder its
landing spot.

The loop runs the simulation at exactly 60 ticks a second and renders once per animation frame.
A frame that runs several ticks offsets each tick's sounds (`audio.setTickOffset`) so they keep their spacing.

A frame of Steel & Dust 2 lays only what shows, as a phone pays for a clear or hidden pixel as much as
for a painted one:

- A zone scene's layer is a picture as large as the screen and mostly clear, so only its painted part
  is laid, and only while that is near the screen (`layer-warp.js`). The parts are data,
  `src/data/backdrops/painted-boxes/`, read off the pictures by `node tools/painted_boxes.js`: run it
  after a layer's picture changes (`test/unit/data/painted-boxes.test.js` fails until then).
- Strips of a swaying layer that move alike are laid as one.
- The road is not drawn under grounds that cover the view (`coversView` in `zone-grounds.js`), and a
  ground with no edge in view is not clipped: a ragged clip is a mask the graphics chip waits for.
- The game's canvas is never drawn onto itself: Safari copies the whole screen first, and Steel &
  Dust 2 dropped frames on every hit that shook it. What covers a shaken frame's edges goes by way of
  a canvas of its own (`src/render/shake-edges.js`).
- A gradient that lies over the view is painted once and stamped (`drawStamped`): one made and filled
  anew each frame doubled the work of Safari's graphics process (`src/render/scene/zone-grade.js`).

Long sessions must not grow:

- A run of Steel & Dust 2 holds the pictures of the road it is on and the next one, and lets go of
  every road before them (`keepRoads` in `src/render/scene/backdrop.js`). The zones of one road stay
  together: the browser decodes a picture only as it is drawn, so letting go of them zone by zone
  saves some 15 MB of 200 and would have to load them again on a walk back.
- Every one-shot sound and every step of the music is built through `playOneShot`
  (`src/audio/live/one-shot.js`), and bank voices release themselves the same way: when the last
  source ends, every node it built is disconnected. Safari keeps connected nodes in the audio graph,
  so anything left connected piles up run after run until the sound stutters and stops.
- Safari also keeps a source that was started, with all the sound it holds, until it has ended, and
  one that is disconnected as it is stopped never ends: the page grew by a song with every zone. So
  a stopped loop is disconnected only once it has ended (`src/audio/score/tape/let-go.js`,
  `releaseWhenEnded` in `src/audio/live/one-shot.js`), a song's reel leaves memory only then, and
  the music that is cut off for the title runs on into a silent drain (`unplugTape`).
- The bank's effects are synthesized in a web worker (`src/audio/bank/bank-worker.js`), as a big one
  takes a phone several frames. In a browser that has no worker for it they are made on the page, a
  few at a time (`bank.js`). Playing sound and decoding songs already run off the page's thread.
- A road of Steel & Dust 2 may have music of its own (`score` in its spec, `src/data/scores/`), in
  place of the title, battle and boss songs. A score has a song for each zone (by its `scene`), for
  the boss and for the loot after him (`songOf`): up to three MP3 loops of one song, made of real
  instruments in Strudel (strudel.cc), each heard at some heat of the fight (0 nobody about, 1 a
  fight, 2 its worst), which howler.js (`packages/howler/`, inside the game's own audio context)
  starts together and only turns up and down (`src/audio/score/tape/`). `mood.js` reads the song, the
  heat and the tone off the game, and counts only raiders the player can see, so the music never
  gives an ambush away; `conductor.js` counts the beat and changes songs on a bar; `reactions.js`
  answers combos, raiders down and a wave beaten with clips on the next sixteenth. The next zone's
  song is loaded while this one plays, and the one before it leaves memory once it has faded, so no
  more than three are ever held. All songs of a road share a key, as they share the answers.
- A zone may name its weather sound (`ambience`: `rain`, `water`, `cave`, `thunder`;
  `src/audio/live/weather.js`). In Steel & Dust 2 it may also name `wind`, `dryWind` (Preah Khan's, with
  sand in it, which rises with each gust of the zone's own `wind`), `frogs`, `insects`, `crickets`, `echo` (how
  much of every blow the walls give back) and `calls` (bats, a bell, a creaking boat, each about every
  so many seconds, hushed in a fight). Its few loops are made once, one by one as the road starts,
  eased by where the screen is between two zones, silent out of play and let go on the title or on a
  road without any; thunder answers the `cloudFlash` of the same `period`.
- Flashes, glows and afterimages tint one frame at a time into a small least-recently-used cache
  (`src/render/fighters/tint.js`), never a whole sprite sheet.
- `test/regression/bugs/audio-node-leak.test.js`, `songs-held-in-safari.test.js`,
  `tint-memory.test.js`, `test/integration/sim/long-run.test.js` (every Shade, zone after zone) and
  `boss-long-run.test.js` (every road's boss, kept in phase two so its ultimate and hazards keep
  coming) hold these lines.

### Loot

Only some raiders pay: one knocked down now and then spills a few gold coins where it falls, at times
with a gem among them, and on its own odds an apple; every boss leaves a chest (`dropLoot` in
`src/sim/items/loot-drops.js`, called from `knockOutEnemy`; the table, values and timings in
`src/data/loot.js`). The pieces live in `game.loot`, the chests in `game.chests`: a piece fountains
up, bounces lower each time on the floor under it, off a sheer rise and off the screen's edges, then
rolls on along the floor, slowing until it rests, and drops off the end of a deck it rolls over
(`loot-motion.js`); on a mission whose `lootFalls` it falls again once what it lies on is gone. The hero takes a piece only by touching it with their body (their hurt
box), once it has been out a moment: nothing is pulled in from afar, so a piece jumped clear over
stays where it lies (`loot.js`); one no one takes, a raider's or the boss's, blinks out after five
seconds. Phnom Kulen's Thief Monkey (`thief`, `src/sim/brains/enemy/thief.js`) runs for a piece lying
on the road before it fights, snatches it (`snatchLoot`, `src/sim/items/loot-carry.js`), carries it
on its back, its time held, and runs away from the hero to the screen's edge, where it gets away with it;
a blow that lands on it on the way drops the piece, which bounces off as if spilled. A coin is one
coin in the purse and 10 points, a gem ten coins and 100, an apple a bite of health
(`loot-collect.js`); coins taken in a quick run climb a major scale through the coin sound's playback
rate. A chest pops up out of the boss, lands, rattles, bursts open in a column of gold light and
flings its loot out to both sides, fast and slow (`scatterPieces`, `CHEST_SCATTER`), so it bounces and
rolls all over the arena (`loot-chest.js`). When the mission's own boss falls, the loot time starts
(`src/sim/stage/loot-time.js`, `game.lootTime`): every raider left falls with it, none come after,
the clock stops, the music goes quiet, nothing left on the road can hurt the hero (`applyHit`) and
no ultimate starts, and the hero walks about fetching the loot. It ends a short beat after the last
piece on screen is taken or has blinked out, and never runs past `LOOT_TIME.limit`. Only then does the clear start (`stageClear`). A boss
whose type `yields` is beaten, not killed: they stand where they are and play their own `yield` strip,
under a `banner` of their own, and the loot time waits for them (`src/sim/bosses/yield.js`). What the
hero took on the road is counted in `game.missionLoot` (`addToPurse`) for the clear's summary. The
purse (`game.coins`) carries into the next mission with the score, is saved
with the run as each mission starts (`saveCheckpoint`; a save from before the purse loads with an
empty one), and hangs under the score on the HUD (`src/render/hud/purse.js`). The road holds at most `MAX_LOOT` pieces; a
crowd felled at once pays the rest straight into the purse.

Loot draws from a seeded stream of its own (`loot-random.js`), never `Math.random`, and moves the
camera only with a kick, never a shake (whose offsets are random draws), so the raiders and bosses
fight the same whether the hero gathers it or not: coins and gems never change a fight, and an
apple only through the hero's health (`test/regression/loot-leaves-the-fight.test.js`). The art is
in `assets/sprites/loot/` (`src/data/loot-sprites.js`): coins, gems, apples and sparkles at the
fighters' density, the chest at the crates'. Pieces on the road are drawn over the fallen and under
everyone standing; the sparkle where each is taken, over everything. The
sounds are bank sounds of their own `loot` group (`src/audio/bank/loot-pieces.js`, `loot-chest.js`)
that never outrank a blow landing when every voice is busy.

### Behavior lock

`test/regression/` replays bot-played scenarios and compares every 30th tick and every rendered frame
against recorded fixtures: two long runs as the Moss Shade (first captured from the original
single-file game), one shorter run for each of the other Shades, one against each boss kit (Gravel Khan, the Rust
Colossus, Ironhorn, the Cobra Matriarch, the Scorpion Queen, the Gnoll Packlord, the Storm Djinn, the
Furnace Knight, the Sand Pharaoh, the Naga Raja, the Bayon Guardian), one run
through the wide zones
of the fourth mission, one over the hills of the third, one into the second's ambush out of the
trees, one through the seventh, the sandstorm canyon (and its ambush out of the sand), and one
through the twelfth, the Bayon.
Any change to
arithmetic, to the order of `Math.random()` calls or to the order of canvas calls shows up there.
When a change is meant to alter behavior, regenerate the fixtures with `npm run test:regression -- -u`
and review the diff.
The replays swap `Math.sin` and `Math.cos` for a port of V8's fdlibm (`test/support/portable-trig.js`):
on Apple Silicon the native ones round about one result in 200 differently from x64, where the
fixtures were recorded and CI runs, so without it a Mac fails runs no change touched.

## Game: Naga Eleven

The Sochetra story: a boy from a village in Kampong Cham who wins the primary schools cup (7 v 7),
the high schools (11 v 11), the Asian Youth Championship and the World Championship with Cambodia,
told in English and Khmer. Its bible, `games/naga-eleven/README.md`, holds the story, the cast, the
rules every part follows and the contracts the parts meet at; this section is the map.

It keeps Steel & Dust's split and adds three logic folders: `src/story/` (the scene player and the
watch on a match that fires its story moments), `src/campaign/` (the save, the walk through the
chapters, cup tables, XP and levels) and `src/training/` (the three drills' rules). `src/data/`
holds the content: `story/` (four chapters of stages and scenes), `teams/`, `characters.js`,
`moves.js`, `formats.js` (7 and 11 a side: pitch, goals, formation), `progression.js`,
`training.js` and `music/`.

- **The match** (`src/sim/`): one `match` object stepped at 60 Hz, deterministic from its seed
  (its own random, square roots, no trig), so `test/regression/` replays recorded matches to the
  bit. Stats drive play; restarts, halves, lofted passes, volleys and headers are in. Duels
  (`src/sim/duel/`) hang on `match.hooks`: two named stars meeting, or a star's special shot,
  stop play for a choice of moves, and `finishDuel` writes the outcome back. A drawn knockout goes
  to penalties there too.
- **Drawing** (`src/render/`): a camera on a rail beside the near touchline (`camera.js`, 1.45
  canvas px a world unit, the far side smaller), six venues baked once a match
  (`venues/`), the PixelLab footballer recoloured per kit (`actors/`, sheets in
  `assets/sprites/`, its kit ramps in `src/art/sprite-kit.js`), effects, the HUD and minimap, and
  the canvas screens: portraits built from pixel-map parts (`portraits/`), the dialogue box
  (`dialogue/`), backdrops and the title art, duel cut-ins (`duel/`), drills (`training/`), and
  television's intro, goal replay and boards (`cinematics/`, `replay/`). A cinematic camera moves
  through the shows (the bible's "The cinematic camera"): a lens that zooms the cut-ins' art grid
  by whole canvas pixels (`duel/lens/`) along shot lists that are data (`src/data/shots.js`), the
  ball's chase to the goal (`duel/chase/`), and in open play a punch-in on a skill's player with
  slow motion that holds the sim's steps, never slows the sim (`src/ui/flow/match-pace.js`), kept
  to a fifth of a match's real time (`cinema/budget.js`); the player's Cinematic camera setting
  says how much (`cinema/mode.js`). The camera lab (`dev/camera-lab/`, at
  `games/naga-eleven/dev/camera-lab/`, on the live site too) plays any special, keeper outcome or one
  on one frame by frame and tunes its shots live.
- **Sound** (`src/audio/`): every effect and the pinpeat-coloured music synthesized with Web Audio,
  from the match's events.
- **The app** (`src/ui/`): the DOM screens over the canvas (`screens/`: title, menu, chapters,
  hero, line-up, result, quick match, settings, pause, how to play), and the lead's glue:
  `flow/story-run.js` walks a save through the stages screen by screen (pure, tested on the real
  chapters), `flow/` the scene, drill and match sessions (a match session runs the sim, the duel
  shows, the story moments, the replay and the boards), `app/` the screens' actions and what the
  canvas shows, and `main.js` the wiring.

`test/support/pixel-canvas.js` draws any renderer into plain pixels in Node and writes a png, which
is how the art was checked without a browser.

## Game: គិតលុយ

គិតលុយ (Kit Luy, `games/kit-luy/`) is a Cambodian market stall seen from behind its counter: five
plastic stools of customers, each with a bill to settle in riel, a checked krama to count the money
onto, and a till of banded pieces. The player answers by counting money out, never by picking a
number. It keeps Steel & Dust's split, smaller:

| Folder          | Job                                                                 | May touch the DOM or audio? |
| --------------- | ------------------------------------------------------------------- | --------------------------- |
| `src/data/`     | the riel's pieces, stages, tuning, sounds, both languages, settings | no                          |
| `src/lib/`      | the seeded random source, numerals, the rolling count               | no                          |
| `src/sim/`      | the day: customers, bills, the cloth, giving, arrivals, records     | no                          |
| `src/app/`      | the flow between screens, and what each event shows and sounds      | yes                         |
| `src/ui/`       | the views: the sign, stools, bill, cloth, till, shutter and tally   | yes                         |
| `src/audio/`    | the synthesized sounds                                              | Web Audio only              |
| `src/input/`    | presses, keys, the hidden-tab pause (`packages/screen`)             | yes                         |
| `src/platform/` | the save (`packages/host`) and the phone's buzz (`packages/input`)  | yes                         |

**The money** is game pieces, never pictures of banknotes: the central bank's law forbids objects
that imitate riel notes, and Cambodia's notes carry royal portraits. A piece is a flat strip with
one corner cut (`styles/pieces.css`, `src/ui/piece.js`), told apart four ways at once: its hue (one
a value, the only hues on the screen), its figure set in Moul with the thousands large and the
zeros small (៥ over ០០០, so 1,000 is never read as 10,000), the pattern of its end band (beads for
hundreds, teeth for thousands, scallops for ten-thousands) and its place in the till, where each of
the three upper values sits over the value a tenth its size. No word in the game calls a piece a
note but the line in How to play that says it is not one.

**The day** (`src/sim/run.js`, with `give.js`, `arrivals.js`, `storm.js` and `keypad.js`) is plain
data changed by `deal`, `takeBack`, `clearCloth`, `typeDigits`, `eraseDigit`, `clearTyped`, `give`
and `advance`, which say what happened as events (`ask`, `deal`, `take`, `clear`, `type`, `paid`,
`wrong`, `unlock`, `stage`, `left`, `stormed`, `approach`, `arrive`, `closed`) the page drains. Its random numbers come from the seed it carries (`src/lib/rng.js`), so a
seed replays a day. The clock stands still until the first customer is paid, which is what the
title's lesson asks for (500 + 500). Then one customer is always walking up, and arrives
`max(minArrivalMs, firstArrivalMs - arrivalDropMs * served)` later (8,000 ms falling 150 a
customer, to 1,500); one who arrives to five taken stools closes the stall, at that moment. A
wrong count locks the counter 600 ms and stays on the cloth to be put right; customers keep walking
up through the lock, so a wrong count costs time. The customer in front has a patience
(`src/sim/patience.js`, each stage's `patience`, 15 to 20 s) that runs while the day does; at its
end they storm off unpaid (`storm.js`), the cloth goes back to the till, the streak breaks and the
stall loses a trust stamp, the third (`TUNING.trust`) closing it. A payment's speed is the share of
the patience left: 60% and more is `perfect`, 30% `great`, less `good`, adding twice, once or no
times the stage's pay (`TUNING.speedShares`, `speedTimes`) to the pay, the clean count's and the
extra for every fifth in a row. A day is played counting money or on the number pad (`mode`, from
Settings' Answer with): the pad's figures are typed into `run.typed` and given as one amount, which
earns no clean pay, and each mode keeps its own records (`src/platform/save.js`, where a save from
before there were two counts as money). Bills come from a
shuffled bag of the player's mix, so every four customers ask one of each sum left in it, and each
sum has its customer (`src/data/customers.js`): a shopper adds, a moto driver wants change, a cook
buys so many at a price, students share a bill. Stages (`src/data/stages.js`) add pieces to the
till and widen the sums, every answer reachable in the stage's most pieces and ending in hundreds
the stage allows; the pencilled total on the bill goes at the third, unless Settings keeps it.

**Speed and the score** (`src/ui/fuse-view.js`, `praise-view.js`, `src/app/present-speed.js`). The
fuse along the top of the bill is the patience, drawn each frame from the run; under a third it
turns red, ticks each of its last three seconds a step higher on a wood block, and the customer in
front fidgets. One who storms off leaves with a bubble (អត់ចាំទេ!) and a groan, and a trust stamp
on the sign is crossed out. A payment's praise (លឿនណាស់! / ល្អ! / បាន) is stamped over the
customers, never over the bill, with rays behind the best and the seconds it took, and rings its own
run of bars and bells; its earnings burst out of it as chips (sale, fast, neat, extra) that fly to
the sign, which counts up only as each lands. Chips land on the frame clock, not timers. The run of
right answers is stamped beside the takings. The number pad (`keypad-view.js`,
`src/input/keypad-input.js`) is a calculator's big keys in place of the cloth and the till, its
figures following Settings' numerals, typed in ballpoint into the bill's blank.

**The page** is the counter (`styles/page.css`) under the stall's striped awning: a painted sign
(`sign.css`) with the takings, which rolls up to each payment; the stools, drawn as SVG from the
front with their customers (`src/ui/figures.js`, `stools-view.js`), the one walking up placed each
frame from the run, so a pause holds them where they stand; the bill, a page of a duplicate pad
written in ballpoint (Fasthand) whose serial is the customer's number; the cloth, where each value
lies in its own fanned pile with its count; Give; and the till of wads under rubber bands. Every
menu is on the stall's roller shutter (`shutter.css`), which comes down over the counter, so a
covered counter is never time to think, and closes for the day on a tally of the takings counted
out in their fewest pieces and the first bills got wrong.

**Motion.** Only transform, opacity and, once per bill, a clip that writes it, ever move. A piece
counted out is thrown from its bundle and turns once before it lands on its pile; given, the count
is carried up into the blank, the stamp comes down with a ring of ink and jolts the pad, the earnings
are written in red, the paid bill is torn off and thrown aside with its stamp, and the next is
written in front of the player 180 ms later. A wrong count knocks the counter, hops the piles and
writes what was wrong. Customers bob as they walk up, settle on their stool, and stand up and go,
or walk to the stall next door; the last free stool flashes. When the stall closes the counter
dims, and the shutter comes down a beat later and bounces once. With reduced motion none of it
moves.

**Sound** is synthesized (`src/audio/`, voices as data in `src/data/sounds.js`): paper and a wooden
tick for each piece, lower for a bigger value; the count handed over replayed as a rising run on
roneat-like wooden bars with a cart's bell; a rubber stamp; two knocks on wood for a wrong count; a
megaphone call in each customer's own two pitches as they sit; a rubber band's twang for new
bundles; the shutter coming down. No music track: the money is the melody.

## Game: Garuda Skies

Garuda Skies (`games/garuda-skies/`) is a jet dogfight drawn with WebGL 2 at a low resolution:
offline against bots, or online over the live service's arena (see "Live service").

| Folder                                | Job                                                                    | May touch the DOM or audio? |
| ------------------------------------- | ---------------------------------------------------------------------- | --------------------------- |
| `src/data/`                           | aircraft, worlds, rules, settings, sounds, tunes, the touch skin       | no                          |
| `src/art/`                            | every colour: the worlds, their palettes, aircraft, effects, interface | no                          |
| `src/lib/`                            | numbers, axes, the wrapped world's distances, the seeded random source | no                          |
| `src/sim/`                            | a match: flying, bots, gun, missiles, falls, score                     | no                          |
| `src/worldgen/`                       | a world from its recipe, in workers                                    | workers only                |
| `src/models/`                         | the aircraft and everything that stands on the land, as code           | no                          |
| `src/engine/`                         | the renderer: textures, passes, shaders                                | WebGL only                  |
| `src/effects/`, `src/cameras/`        | trails, smoke, blasts and scorch; the three views and their blend      | no                          |
| `src/scene/`                          | what of a match the renderer is given each frame                       | no                          |
| `src/online/`                         | the room, the server's clock, the other pilots' jets                   | WebSocket only              |
| `src/ui/`, `src/screens/`, `src/hud/` | the pixel letters and cards, the menus, the flight display             | a canvas only               |
| `src/input/`, `src/audio/`            | mouse, keys, gamepad, touch; the synthesized sound                     | yes                         |
| `src/app/`                            | the flow between screens and the pacer                                 | yes                         |

**The world** is a height map of 2048 by 2048 cells of 6 m that repeats every 12,288 m, so a jet
flies on for ever and never meets an edge; every distance in the game is measured the short way
round (`src/lib/wrapped.js`). A recipe (`src/worldgen/recipes/<id>/`) gives its outline, relief,
shore, plants, colours and props; `build-world.js` runs the steps over a pool of workers. The
recipes use only sums, products, square roots and rounding for the land, so every machine makes the
same land: online, each page builds its own.

**The picture:** the land is found by marching a ray for each pixel over levels of the height map,
the aircraft and props are flat-shaded meshes drawn over it, and the last pass draws a dark outline
round them and puts each pixel on the world's palette by a 4x4 Bayer pattern. The canvas is scaled
up in whole steps. The menus and the flight display are a second canvas with dots of its own size,
so they stay sharp when the pacer makes the world's dots bigger.

**On a phone** the game plays upright and sideways. `Stage.area()` (`src/app/stage.js`) says which
(`isUpright`) and how much of the foot the thumbs cover (`thumbs`), and the menus, the flight
display and the cockpit lay themselves out from it; the touch skin has a layout for each. The
stick's zone stops short of the sky over it (`styles/touch.css`), where a finger looks round
(`src/input/glance.js`). The cameras (`src/cameras/look-round.js`) and the flight display read that
look, never the match, so looking about changes no flight.

**A match** (`src/sim/match.js`) is plain data moved on in steps of 25 ms at most; what happened comes back
as events, which the page turns into sound, shake and words (`src/app/feedback.js`). A seat is
flown by the player, a bot or, online, another page, and all three give the same orders
(`src/sim/orders.js`). No jet can crash: `look-ahead.js` reads the land ahead and `assist.js` pulls
up in time. Most hits wins, then fewest falls; nobody wins without a hit, or level on both.

**Online** each page flies its own jet and tells the room where it is 20 times a second; the
others draw it a moment in the past, between two states they know (`src/online/track.js`). The room's
maker flies the bots. A page alone decides that its own jet is hit, and the service keeps the tally.
If the maker leaves, the next pilot's page takes the bots over.

## Live service

`apps/live/` lets players of any game in its list meet and talk: Morodok Angkor's New Year's Eve
first, other games later. It is its own Railway service (`docs/deploy-railway.md`, "The live
service"), so a push to the arcade never restarts it and a busy night never slows the arcade.

- **Parties:** `POST /api/party/make` gives a 6-letter code with no look-alikes (0 / O, 1 / I / L);
  friends `join` with it, up to 8. Make and join answer a `key` the game keeps; every later call
  (`state`, `leave`, `remove`, `/api/voice/ticket`) sends `game`, `code`, `playerId` and that
  `key`. A `playerId` is random, made on the device. The maker can `remove` a member, who can't come
  back into that party; when the maker leaves, the longest-standing member takes over. Parties are
  in memory only and forgotten after 6 hours unused. Names are checked again here.
- **Voice:** the voice itself goes through a LiveKit server (UDP, which Railway can't carry). A
  ticket is a token signed with the LiveKit secret, for one party's room
  (`<prefix><game>-party-<code>`), for a microphone only (no camera, screen, data or admin), valid
  10 minutes to join. Before each ticket the room is made with room for 8; a removed member or one
  who leaves is taken out of it.
- **Sites:** unlike the arcade's API it is called from other sites on purpose, so it answers CORS,
  only to the addresses in `ALLOWED_ORIGINS`; a POST from any other page is refused. Errors are
  `{ "error": "<word>" }` (`full`, `removed`, `no-party`, `not-member`, `not-maker`, `bad-name`,
  `bad-code`, `bad-game`, `slow-down`…), which each game turns into its own words.
- **Phone pads:** a WebSocket at `/api/pad` (`src/pads/`). A game opens it with
  `role=host&game=<id>&pad=<its pad page's path>` and is told a 6-letter code, the link to its pad
  page on its own site (the page's origin, which must be in `ALLOWED_ORIGINS`) and that link as a QR
  code, an SVG image (`qrcode-generator`). A phone joins with `role=phone&game=<id>&code=<code>`, up
  to 4 a room. The service passes each phone's buttons to the game and the two devices' WebRTC
  signals and the phone's player (`seat`) both ways, rebuilt from the fields needed (off Railway, a
  link names the Mac's Wi-Fi address in place of `localhost`, `LAN_ADDRESS` or found); it closes a
  socket with a word (`no-room`, `full`, `slow-down`, `closed`). A room lives as long as the game's
  socket, a phone that misses a 30 s ping is let go, and a socket may send 300 messages in 10 s.
- **Arena:** a WebSocket at `/api/arena` (`src/arena/`) relays matches of up to 8 pilots. It knows
  no game: a game sends numbers, and the service checks their bounds, rebuilds each message field by
  field and passes it on. It owns the rooms, seats, phases, clock and tally. A page connects with
  `role=make|join|quick&game=<id>&name=<name>&look=<0..15>` (and `code` to join): `make` opens a
  private room with a lobby, `quick` takes a seat in any public room, which never waits and flies
  the next map 12 s after a match. People are pilots 1 to 8, bots 11 to 17; the maker's browser
  flies the bots, so it alone may speak for them, and only a jet's owner is believed that it went
  down, so nobody can claim points. The newest state of each pilot goes out 20 times a second
  (`skies`). A refused socket is closed with a word (`bad-name`, `no-room`, `full`, `slow-down`,
  `busy`, `closed`); a socket may send 60 messages a second for each pilot it flies and 1 KB each,
  an address may hold 4 sockets, the service 200 rooms, and a lobby left silent for 20 minutes
  closes. `GET /api/arena/status?game=<id>` answers `{ pilots, rooms }`, for a menu.
- **Limits:** 40 calls in 10 s and 6 parties made a minute per address (the server's rate limit);
  a pad room opened, or an arena asked to `make` or `quick`, counts as a party made.

## Tests

Each app keeps its tests next to it, split by kind, and Vitest runs them as three projects:

| Folder              | Project       | What belongs there                                                                                                                                                                                     |
| ------------------- | ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `test/unit/`        | `unit`        | one plain function or module at a time                                                                                                                                                                 |
| `test/integration/` | `integration` | several modules together: the real HTTP server, the whole arcade rendered with its fakes (`support/render-arcade.tsx`, happy-dom), the game menus on their real markup, whole fights in the simulation |
| `test/regression/`  | `regression`  | the recorded game runs and sound bank, and one test per fixed bug (`regression/bugs/`, `regression/past-fixes/`)                                                                                       |

`apps/web/games/steel-and-dust/test/support/` holds the scenario bot, the recording canvas and the
game drivers the regression and integration tests share. `apps/web/games/kit-luy/test/support/`
holds its bot, which plays a seeded day for the recorded runs, and `open-page.js`, which boots the
game's own page in happy-dom with frames the test steps. The arcade's tests mirror its `src/`
(`arcade/test/unit/api/catalog/view-models.test.js` tests `arcade/src/api/catalog/view-models.js`),
and `arcade/test/support/` holds its harnesses, its fakes and `arcade-files.js`, which finds the file
an address names as the server does. `arcade/test/integration/layout.test.js` holds `arcade/src/` to
its layout (`CLAUDE.md`, "Layout of the arcade"). `npm run typecheck` checks the arcade's
TypeScript (`tsconfig.json`); its plain logic modules stay JavaScript, typed from their code.
