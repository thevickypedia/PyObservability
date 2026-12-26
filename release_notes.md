Release Notes
=============

v5.2.0 (12/26/2026)
-------------------
- [469f376](https://github.com/thevickypedia/PyObservability/commit/469f3760d099277ca07f17f9ddbea5178baf27c5) chore: Release ``v5.2.0``
- [83a6e77](https://github.com/thevickypedia/PyObservability/commit/83a6e774a5c36da672693d25695ad76a22f91795) feat: Update ``KumaConfig`` to support any monitor type
- [42a1aa9](https://github.com/thevickypedia/PyObservability/commit/42a1aa909c4815f7500cf0f8750ae427e6ef9a16) chore: Update .gitignore
- [f38428e](https://github.com/thevickypedia/PyObservability/commit/f38428ebf158422d4f8e418cd4f2a91d17fb76d2) feat: Use the latest features from ``fastapi-ui-auth`` to improve session management
- [b1b01c1](https://github.com/thevickypedia/PyObservability/commit/b1b01c1df7d2dfd8535f4e97f6b59c8ffdcddc9a) chore: Update dependencies
- [3428dd9](https://github.com/thevickypedia/PyObservability/commit/3428dd9abf182c828835d9725abbba533130b0fa) feat: Support ``TCP Port`` monitor types
- [1194a0a](https://github.com/thevickypedia/PyObservability/commit/1194a0a3953b20727cf3b186ea0cd83ac8a1bdbd) chore: Update release notes for v5.1.0

v5.1.0 (10/05/2026)
-------------------
- [f3ddd74](https://github.com/thevickypedia/PyObservability/commit/f3ddd748d750131873a2e8e457d9c8b310c7e71c) chore: Release ``v5.1.0``
- [a67cc58](https://github.com/thevickypedia/PyObservability/commit/a67cc582c417e3ed8e6f2bc5225a1e4b8471af6f) feat: Add a timer in the UI to indicate session timeout
- [818fdac](https://github.com/thevickypedia/PyObservability/commit/818fdace4769fa38837da23165d579958eeb8d8c) perf: Add an upperbound for the timeout
- [855adef](https://github.com/thevickypedia/PyObservability/commit/855adef931ef8b35d203bcd91b45cf3ae04a585c) feat: Indicate UI when the timer has elapsed
- [c434adc](https://github.com/thevickypedia/PyObservability/commit/c434adcc9709f5d7145e8e904d948232f0df44f9) feat: Add params to control observability streaming timeout
- [482cba2](https://github.com/thevickypedia/PyObservability/commit/482cba22003ef8f264db665e1d408c073b551c84) chore: Update release notes for v5.0.5

v5.0.5 (08/31/2026)
-------------------
- [57e0ae0](https://github.com/thevickypedia/PyObservability/commit/57e0ae036abe546dbea0f7cc37c36a60f7a7d63c) chore: Release ``v5.0.5``
- [bc224a4](https://github.com/thevickypedia/PyObservability/commit/bc224a4357c1d55948049750804193340d291f10) chore: Update dependencies
- [7b513c0](https://github.com/thevickypedia/PyObservability/commit/7b513c076a8309219732766457f617c2d57c3bc7) refactor: Ignore auth for health check endpoint
- [d273834](https://github.com/thevickypedia/PyObservability/commit/d2738347624830b9f770b1c0ce5b9ab1519d325b) fix: Add incorrect param for ``FastAPI-UI-Auth`` and add type hints
- [c6ba753](https://github.com/thevickypedia/PyObservability/commit/c6ba753e0330acfcf7c951ba54d95fa90c02761b) chore: Update release notes for v5.0.4

v5.0.4 (06/28/2026)
-------------------
- [3d24684](https://github.com/thevickypedia/PyObservability/commit/3d246848bbd669c472e054f62819cd078645cb7a) chore: Release ``v5.0.4``
- [8eb5ea9](https://github.com/thevickypedia/PyObservability/commit/8eb5ea9ee18cb94b646ce251bb0651a148a39274) perf: Implement a pydantic model for kuma config
- [b3bd2ea](https://github.com/thevickypedia/PyObservability/commit/b3bd2ea674e5ac3fd37ba7d79808ecff69e72953) perf: Filter inactive Kuma monitors
- [cbc2dd2](https://github.com/thevickypedia/PyObservability/commit/cbc2dd2a3fea1a4acd0a0d1c0d328729a3c73a05) chore: Update deps
- [9652344](https://github.com/thevickypedia/PyObservability/commit/9652344e7ce36134dc606770c7f4660d60ddf09f) chore: Update release notes for v5.0.3

v5.0.3 (06/01/2026)
-------------------
- [786205f](https://github.com/thevickypedia/PyObservability/commit/786205f769a750df153b6ccab813ecb3a6cd0a25) chore: Release ``v5.0.3``
- [b6111a5](https://github.com/thevickypedia/PyObservability/commit/b6111a5b467a48f58091eb9ca255e4401cbb6a62) fix: Add missing version information for GitHub runners after launch of ``v2.334.0``
- [2507b6e](https://github.com/thevickypedia/PyObservability/commit/2507b6ee858148083249861bb4b37cb3dd4d9f9f) chore: Update release notes for v5.0.2

v5.0.2 (03/25/2026)
-------------------
- [d406cf6](https://github.com/thevickypedia/PyObservability/commit/d406cf6d2ddaf45ed20598615c0e7c6cc334e90d) chore: Release ``v5.0.2``
- [884e93e](https://github.com/thevickypedia/PyObservability/commit/884e93eb99532322a5b1f7675a294fff30bcf1bc) fix: Add missing ``request`` param for ``TemplateResponse`` required by ``starlette==1.0.0``
- [02287d1](https://github.com/thevickypedia/PyObservability/commit/02287d184e281cf5dc4ecf65f7be39f44eb2df9e) perf: Reuse auth timeout to stop streaming and gracefully close the server session
- [5e67c7a](https://github.com/thevickypedia/PyObservability/commit/5e67c7a1010f59f8b2500e3077b0a63d564ba1d2) chore: Update release notes for v5.0.1

v5.0.1 (03/13/2026)
-------------------
- [22b8e25](https://github.com/thevickypedia/PyObservability/commit/22b8e257f37cf07964d780542ecd6104ee97a32d) chore: Release ``v5.0.1``
- [9c98509](https://github.com/thevickypedia/PyObservability/commit/9c9850914bd3eb37b4265092c5f0cebb56d0b5cd) feat: Make ``git_url`` configurable via environment variable [OR] kwargs
- [766fba8](https://github.com/thevickypedia/PyObservability/commit/766fba87620201ecad88b1849e466710e7243334) perf: Add request timeout for GitHub and server version checks
- [0baa537](https://github.com/thevickypedia/PyObservability/commit/0baa537f0eb9e875db5f8d3b856cf85f928a2919) fix: Resolve inconsistent per core sparklines exceeding the window
- [c318388](https://github.com/thevickypedia/PyObservability/commit/c3183883d7240301767c80521fb3295dab2549e0) chore: Update release notes for v5.0.0

v5.0.0 (03/06/2026)
-------------------
- [e534b22](https://github.com/thevickypedia/PyObservability/commit/e534b2298234a23396c8067e4fcebe1a2b88451c) chore: Release ``v5.0.0``
- [a29da8a](https://github.com/thevickypedia/PyObservability/commit/a29da8a01924094890b60e37aa3ce3d0d429070a) refactor: Upgrade ``FastAPI-UI-Auth`` and update API routing logic for authentication
- [e6c2d14](https://github.com/thevickypedia/PyObservability/commit/e6c2d141292d9bc9b9976f530d013a99c987fc7b) docs: Update README.md
- [e3b74a1](https://github.com/thevickypedia/PyObservability/commit/e3b74a1d542d9b586141873e9b7b42fadf7e1ba2) chore: Update project metadata in ``pyproject.toml``
- [745e07a](https://github.com/thevickypedia/PyObservability/commit/745e07a1d7096d5636d55a6fae7a0c9b5371c160) feat: Include an option to switch between legacy and modern UI
- [f9bdad6](https://github.com/thevickypedia/PyObservability/commit/f9bdad66954f424ac48e7cba3ff452aced10ee78) style: Switch UI to look like grafana dashboard with real-time metrics
- [fc6d77b](https://github.com/thevickypedia/PyObservability/commit/fc6d77bfb002b2e6903840ea1ff79ca9160bc7f0) chore: Update release notes for v4.0.0

v4.0.0 (03/04/2026)
-------------------
- [0c7e67f](https://github.com/thevickypedia/PyObservability/commit/0c7e67f8b50cc6a3192340447473849f1a5c017b) chore: Release ``v4.0.0``
- [01aea2f](https://github.com/thevickypedia/PyObservability/commit/01aea2fadcdb6559224cf21308189312d3192cb7) docs: Update README.md
- [dd386d0](https://github.com/thevickypedia/PyObservability/commit/dd386d06425f01670d095275dc1b3b197ff1d6d4) chore: Add a log statement when prometheus is enabled, update ``.gitignore`` and include a sample ``secrets.json`` file
- [0924fa8](https://github.com/thevickypedia/PyObservability/commit/0924fa83fa5ea291d538271f22ea1ff697528f76) fix: Secrets passed through ``json``/``kwargs`` should override conflicting env vars
- [cac7f5d](https://github.com/thevickypedia/PyObservability/commit/cac7f5dc29f489b33b7bfa03b4e44c08ad9c509e) perf: Replace all hard-coded prometheus metric keys with a fetcher
- [5850cbe](https://github.com/thevickypedia/PyObservability/commit/5850cbe81c738485a5c088ea31ae59a4c03e9591) refactor: Filter docker health check logs in ``uvicorn``
- [45f92f5](https://github.com/thevickypedia/PyObservability/commit/45f92f54e57da189564728e599f37962b5af38a9) fix: Restore ``prometheus.yml`` file to avoid connectivity issues with ``grafana``
- [6cdab9b](https://github.com/thevickypedia/PyObservability/commit/6cdab9b03b285a8afe5ca78663df3e9c2c0c7182) refactor: Remove ``yaml`` and ``yq`` dependency to improve stability
- [e04f1c4](https://github.com/thevickypedia/PyObservability/commit/e04f1c4a4ebdc76c7c8214fb3eb44cfec0dd9eee) fix: Avoid missing metrics through UI when prometheus in not enabled
- [9a07144](https://github.com/thevickypedia/PyObservability/commit/9a071445a5eb9e19b3c6baefd7f9595d85558d0f) perf: Remove ``prometheus.yml`` file usage and improve stability for container launches
- [1a7e904](https://github.com/thevickypedia/PyObservability/commit/1a7e904bbecee62d45d7fd5331b80a3d6a29ce68) perf: Stream metrics to endpoint only when prometheus is enabled
- [3569204](https://github.com/thevickypedia/PyObservability/commit/3569204c4719ab189809dce765e3e9f8b116a7be) build: Add a launch script along with samples for grafana dashboard with prometheus data source
- [9925f38](https://github.com/thevickypedia/PyObservability/commit/9925f38bf0540d02a43f1198b26081f70fb06466) chore: Update gitignore and remove legacy compose files
- [8a2cd41](https://github.com/thevickypedia/PyObservability/commit/8a2cd41e34c091ef2e52f85af28d8b341f793b2d) perf: Add docker compose files for ``grafana`` and ``prometheus``
- [3a5c630](https://github.com/thevickypedia/PyObservability/commit/3a5c630c7605efa2661095fceb45a31a71d414e9) feat: Make ``/metrics`` endpoint secure through ``HTTPBasicCredentials``
- [33aba57](https://github.com/thevickypedia/PyObservability/commit/33aba57bd60f188fb6fe75a590ee8f18c2ddda33) feat: Add a new ``/metrics`` endpoint to support ``prometheus`` plugin for ``grafana`` dashboard
- [58f65d8](https://github.com/thevickypedia/PyObservability/commit/58f65d810f72ab2245bd490dfe4fe68e75bdcc73) chore: Update release notes for v3.2.2

v3.2.2 (02/24/2026)
-------------------
- [2cf9448](https://github.com/thevickypedia/PyObservability/commit/2cf94482bf125d8ebba98419f1697248dcc176da) chore: Release ``v3.2.2``
- [6dff9cf](https://github.com/thevickypedia/PyObservability/commit/6dff9cfdd15be12b97f038f31d834482980ab73e) perf: Include a helper function to join url and add query params
- [9e5e4e5](https://github.com/thevickypedia/PyObservability/commit/9e5e4e57c40514ca6123911326b6beda36c8499e) feat: Include host version information in the UI
- [c24dd32](https://github.com/thevickypedia/PyObservability/commit/c24dd328a9aebc4b3bcb6011d97612c1499153a2) chore: Update release notes for v3.2.1

v3.2.1 (02/08/2026)
-------------------
- [d494df5](https://github.com/thevickypedia/PyObservability/commit/d494df55e3b63b20728686e13313b207927cced3) chore: Release ``v3.2.1``
- [f1a0740](https://github.com/thevickypedia/PyObservability/commit/f1a074006358ade675a264a0030015d6c7a1b4ed) style: Set hove-button logic to nearest node
- [9c6f368](https://github.com/thevickypedia/PyObservability/commit/9c6f3682b0185f08bf396344ce4cb6ea6f4ab35d) style: Group all the nodes' metrics in the hover-balloon logic
- [9e066f9](https://github.com/thevickypedia/PyObservability/commit/9e066f93da2654c60923623bf0f26aea05f58cf7) style: Improve hover-balloon logic for aggregated metrics
- [4c29840](https://github.com/thevickypedia/PyObservability/commit/4c298405c4c903a4ba8030b62ba95062e976c942) fix: Handle connection error for kuma server endpoint
- [07d6961](https://github.com/thevickypedia/PyObservability/commit/07d69613a4141b1e5ccbc842e950bf48d1894908) perf: Include a ``wait_timeout`` for socketio connection in kuma tab
- [cf4417a](https://github.com/thevickypedia/PyObservability/commit/cf4417a5680d9b74ad5c1a38a1bea631bdde50cd) chore: Update release notes for v3.2.0

v3.2.0 (02/06/2026)
-------------------
- [13189df](https://github.com/thevickypedia/PyObservability/commit/13189dfd12dacf7de64fad0005efd2ba82e7de7c) chore: Release ``v3.2.0``
- [2e091ce](https://github.com/thevickypedia/PyObservability/commit/2e091cec36d7febea3132585dcc172afdbcfc321) fix: Handle errors from GitHub API to avoid crashing
- [65c614f](https://github.com/thevickypedia/PyObservability/commit/65c614f589d7260bf497cb70949b399e55bb806b) perf: Remove exception handlers from kuma endpoint
- [78afe22](https://github.com/thevickypedia/PyObservability/commit/78afe2249925a6da6b2837e3ff42fc0967ac7849) fix: Ensure tabs aren't left disabled from older sessions
- [898d0e3](https://github.com/thevickypedia/PyObservability/commit/898d0e305947193ecd1dcd41612a6918d43bcb70) perf: Extend default interval for both kuma and runners interval
- [954f467](https://github.com/thevickypedia/PyObservability/commit/954f467014d5df63999ac99a0f41c8483a69a24c) perf: Disable ``GitHub Runners`` tab when nodes are loading
- [f567073](https://github.com/thevickypedia/PyObservability/commit/f56707301ac573e6b21063d7596acb309b783768) fix: Avoid freezing on a particular view when refreshed
- [b9e1193](https://github.com/thevickypedia/PyObservability/commit/b9e1193f3d90c9d0aacbd9d3cd40fe0b5792b63d) perf: Increase interval option for kuma and runners' metrics
- [df3093c](https://github.com/thevickypedia/PyObservability/commit/df3093c782a7e537814cd5f5d89029d32b77f6d8) chore: Update release notes for v3.1.0

v3.1.0 (02/06/2026)
-------------------
- [bf3335e](https://github.com/thevickypedia/PyObservability/commit/bf3335e58bfde053a453a73200cbfbfceb8fe71d) chore: Release ``v3.1.0``
- [7fb1ac3](https://github.com/thevickypedia/PyObservability/commit/7fb1ac3db85b21c9bda4e03cd37968444b3ccc7a) feat: Interval option, static page refresh, logout ability in tabs and no title if only nodes tab is rendered
- [1269b84](https://github.com/thevickypedia/PyObservability/commit/1269b849a775dd89bcca89e254510eba1fe16f21) feat: Add more alias options for env vars
- [a82e164](https://github.com/thevickypedia/PyObservability/commit/a82e16468617f6b0223f954d0d88062c20e4a9d7) perf: Avoid collecting all runners immediately after parsing results from GH API
- [d88f5d9](https://github.com/thevickypedia/PyObservability/commit/d88f5d97765d8c194fdd69897d8f51b407a11425) refactor: Remove ``self-hosted`` label for GitHub runners and sort the labels before response
- [3f3bf80](https://github.com/thevickypedia/PyObservability/commit/3f3bf804825b90d8699bdd3d4ed753332e88a252) chore: Update release notes for v3.0.0

v3.0.0 (02/05/2026)
-------------------
- [6416ad5](https://github.com/thevickypedia/PyObservability/commit/6416ad582e5ec1b899b4334b0eea6d0a031fdbfc) chore: Release ``v3.0.0``
- [b908038](https://github.com/thevickypedia/PyObservability/commit/b90803816fb8f7f0d4a1b462afd18ebcd20af6b7) docs: Update README.md
- [af93ed0](https://github.com/thevickypedia/PyObservability/commit/af93ed0ce41aa3541439132c757abb25f46f372e) feat: Render tabs individually without dependencies
- [d551fa0](https://github.com/thevickypedia/PyObservability/commit/d551fa006316376698a7a70d7c455c50400bf36e) feat: Add UI and backend API endpoint for GHA runners
- [a7dc3d3](https://github.com/thevickypedia/PyObservability/commit/a7dc3d38b3f1b2b1e761d6dbaf83867083242397) docs: Add missing docstrings
- [2b5c190](https://github.com/thevickypedia/PyObservability/commit/2b5c190b932c333b7edd859744db72e001a64b04) refactor: Remove dead code
- [0f099ec](https://github.com/thevickypedia/PyObservability/commit/0f099ec8982f0126823b702c074d3d03277a6586) feat: Update backend code to include GitHub actions runners' status
- [55b6496](https://github.com/thevickypedia/PyObservability/commit/55b649618beb8ca947106220228c6a215cc558a5) chore: Update release notes for v2.2.1

v2.2.1 (02/05/2026)
-------------------
- [4fa507d](https://github.com/thevickypedia/PyObservability/commit/4fa507d34891ed3fbf00c238101b5e024f232e8f) chore: Release ``v2.2.1``
- [bfa68c2](https://github.com/thevickypedia/PyObservability/commit/bfa68c205d04b0705ec3a4b9e1099e9ecd919c29) perf: Use a fallback func if kuma IP is also localhost
- [57b4fe7](https://github.com/thevickypedia/PyObservability/commit/57b4fe7eea59cf9b51f0c66c9dc55717cf01bb80) perf: Replace all local hostnames with an internal IP host
- [e937af8](https://github.com/thevickypedia/PyObservability/commit/e937af864430daf2ec86ebb83c8bb731e8c21335) style: Change color code for hyperlinks
- [ff379a0](https://github.com/thevickypedia/PyObservability/commit/ff379a07481967b41d1f339bc85ad1c1b395b131) style: Add hyperlink is description is a URL in kuma table
- [031fbd0](https://github.com/thevickypedia/PyObservability/commit/031fbd09e138779806a180e7ae6f3e733474af88) chore: Update release notes for v2.2.0

v2.2.0 (02/05/2026)
-------------------
- [1f50d35](https://github.com/thevickypedia/PyObservability/commit/1f50d35ba35968766068cae0336fa316cac5fc83) chore: Release ``v2.2.0``
- [22d918b](https://github.com/thevickypedia/PyObservability/commit/22d918bfb2466b817f59ef3373153d9c8bd37e68) feat: Add a new column ``description`` for kuma UI
- [ef7fca0](https://github.com/thevickypedia/PyObservability/commit/ef7fca0821e6ec58e433517a869a00a4cb1e23fc) fix: Update sorting logic to work for IP addresses
- [89af7b4](https://github.com/thevickypedia/PyObservability/commit/89af7b40b964dfb12085c66ff68f5c0e546457f0) refactor: Rename ``Node`` to ``Host`` in kuma data
- [413902e](https://github.com/thevickypedia/PyObservability/commit/413902e416208788aa036fbfd65c99233565ebcd) chore: Update release notes for v2.1.1

v2.1.1 (02/05/2026)
-------------------
- [22300f3](https://github.com/thevickypedia/PyObservability/commit/22300f3d716fc66bccfdb2e7f7a8c8bfe98f0739) chore: Release ``v2.1.1``
- [520e6b6](https://github.com/thevickypedia/PyObservability/commit/520e6b60e423c3fcb0d9ab3daa538f4b8a0e3ac7) fix: Disable ``kuma`` tab only when available
- [67f365b](https://github.com/thevickypedia/PyObservability/commit/67f365b26ba83a29780aa7ca944cb9c2fb561b8e) refactor: Log the number of monitors received
- [1f5a277](https://github.com/thevickypedia/PyObservability/commit/1f5a277f13a73b14bca674a81a6a7756c519ee56) perf: Disable navigation to ``Uptime Kuma`` tab whilst node(s) information is being retrieved
- [8ff9e0c](https://github.com/thevickypedia/PyObservability/commit/8ff9e0c7b51ccd369a70fffe613de6567427a3fd) chore: Update release notes for v2.1.0

v2.1.0 (02/05/2026)
-------------------
- [39df955](https://github.com/thevickypedia/PyObservability/commit/39df95558655ea71e1a464d397471e201fce5d5a) chore: Release ``v2.1.0``
- [0ac5906](https://github.com/thevickypedia/PyObservability/commit/0ac590637e2d16e6014579ea11906a10fae90ddc) lint: Remove unused import
- [6781dcc](https://github.com/thevickypedia/PyObservability/commit/6781dcc91341fa795f53da3d63f478016c2e8094) fix: Update GHA to avoid intermittent failures on missing path
- [b0fee86](https://github.com/thevickypedia/PyObservability/commit/b0fee86412a8576e1b9b7fceec880f33f4eee881) fix: Resolve fastapi-ui-auth dependency conflict
- [d1a1aaa](https://github.com/thevickypedia/PyObservability/commit/d1a1aaa4bceb944bdfdf3d7ddd7dcaa670368542) refactor: Change ``tag_names`` to ``tags`` in kuma response payload
- [d954684](https://github.com/thevickypedia/PyObservability/commit/d954684b6a5e4804a09e436c7ab29173c08b1d1d) fix: Change dry run ``kuma_data`` from ``dict`` to ``list``
- [8c27375](https://github.com/thevickypedia/PyObservability/commit/8c273753405dd503f63a60ae6671f2bf1e53a53e) perf: Remove grouping logic for kuma data on the server side
- [89441ac](https://github.com/thevickypedia/PyObservability/commit/89441acecc5234ba70181b6cd84cc30f0243145c) chore: Update release notes for v2.0.0

v2.0.0 (02/05/2026)
-------------------
- [66722ca](https://github.com/thevickypedia/PyObservability/commit/66722ca1b139d9e6dbda5bfbc2ee5382045b83c4) chore: Release ``v2.0.0``
- [74c8b81](https://github.com/thevickypedia/PyObservability/commit/74c8b81fdd3c376999df602547d326cdfe56e72b) docs: Update README.md
- [e547417](https://github.com/thevickypedia/PyObservability/commit/e5474177f0cecdca25e009f0ad6ff64aadb9c0a8) feat: Include kuma timeout option and objectify kuma rest API client
- [9292ffc](https://github.com/thevickypedia/PyObservability/commit/9292ffcddb8cc09237ec57050442ffa58334e4f5) docs: Update docstrings and run linter
- [f720fb5](https://github.com/thevickypedia/PyObservability/commit/f720fb5408bdfcde028648a34bd3cd0e562530e2) refactor: Rename all services' references kuma
- [fe652a6](https://github.com/thevickypedia/PyObservability/commit/fe652a6f6d2f43a3bbb2f797cb5a1bda32429a8f) style: Display `nodes` and `services` tab only when kuma is enabled
- [db90cb8](https://github.com/thevickypedia/PyObservability/commit/db90cb8cb65ae4a503cfe0920b0b61cfa1bf5740) perf: Reduce kuma specific JS and CSS customizations to avoid redundancy
- [91a7f31](https://github.com/thevickypedia/PyObservability/commit/91a7f316e3f5e25ecf7486bd7e038b1ba730e8a5) perf: Remove dead code related to legacy endpoints table
- [510cf26](https://github.com/thevickypedia/PyObservability/commit/510cf26b9cd4965592e8a218fcaad0298282d186) fix: Restructure the JSON data from /kuma to a proper table
- [8c1fe62](https://github.com/thevickypedia/PyObservability/commit/8c1fe622ff37907d8f75a6a14d359f638d261d1b) refactor: Use a split screen for node vs kuma view
- [1bff957](https://github.com/thevickypedia/PyObservability/commit/1bff957666e13eb78f56a2d5c104905a63f9e7cb) refactor: Integrate kuma information in existing index page instead of a new endpoint
- [f8e3d95](https://github.com/thevickypedia/PyObservability/commit/f8e3d9587961f19b4c362e25e651ddfef424c5f2) feat: Integrate UpTime Kuma on a new endpoint
- [16c06e2](https://github.com/thevickypedia/PyObservability/commit/16c06e2e466824eb905ea509144288053948d508) style: Add more color codes for CPU line graph
- [7ae5050](https://github.com/thevickypedia/PyObservability/commit/7ae5050b1b57e56472020013e2dba9be3608ceac) chore: Update release notes for v1.4.1

v1.4.1 (12/08/2025)
-------------------
- [5b6e83f](https://github.com/thevickypedia/PyObservability/commit/5b6e83f8916833aa639abd82647089ed015fcb97) chore: Release v1.4.1
- [86e0f26](https://github.com/thevickypedia/PyObservability/commit/86e0f260411063ccbb603a177e5be98cef89f64a) style: Avoid adding table vertical padding for first page
- [6ff4400](https://github.com/thevickypedia/PyObservability/commit/6ff4400b20c6389d70356dc271da05126cf45d99) style: Avoid shrinkage in table vertical size to keep pagination consistent
- [83dfa40](https://github.com/thevickypedia/PyObservability/commit/83dfa40fc52d170f52a0985bf5ab0e52808cd192) fix: Avoid node being overridden for PyUdisk metrics
- [67abaad](https://github.com/thevickypedia/PyObservability/commit/67abaad00f545b59ce17b1e7c3b20133d5935236) style: Add page controls and fix container issues in aggregated view
- [79f1b23](https://github.com/thevickypedia/PyObservability/commit/79f1b2394b1c6343597af59aeae084e5b9637260) feat: Include all individual metrics in aggregated view
- [a622da3](https://github.com/thevickypedia/PyObservability/commit/a622da37f307e65e0fe813d6f3c37c861f51aba8) refactor: Remove code redundancy in JavaScript for unified updates
- [06c0854](https://github.com/thevickypedia/PyObservability/commit/06c08542a5aa8b87201123f978aa74cb59d0820c) chore: Update release notes for v1.4.0

v1.4.0 (12/08/2025)
-------------------
- [99492cf](https://github.com/thevickypedia/PyObservability/commit/99492cf52351517a05e7fff571c5dc3c5caafa69) chore: Release v1.4.0
- [30af3bf](https://github.com/thevickypedia/PyObservability/commit/30af3bfa942e15f6e1349b61f1c3f8f253e483a1) style: Align header and sub-header text to center in aggregated metrics view
- [d094719](https://github.com/thevickypedia/PyObservability/commit/d09471962eacc45b6d6465c05018f348d4357777) fix: Remove duplicate logging for uvicorn.default handler
- [c8b3683](https://github.com/thevickypedia/PyObservability/commit/c8b36837df3ed27fc07eac5966d35fcffc127881) lint: Make linter happy
- [4dc1407](https://github.com/thevickypedia/PyObservability/commit/4dc140762286767a8b74bef5a41b4c0e31b84134) perf: Ensure one node's failed response doesn't freeze up the unified metrics view
- [5c19c5a](https://github.com/thevickypedia/PyObservability/commit/5c19c5add5267a0d9cb42e5b0adb779b8b8281be) refactor: Create a re-usable func to aggregate disk metrics in JS
- [24a72df](https://github.com/thevickypedia/PyObservability/commit/24a72df5c5376fdb9a5f90ef3224c838ba87e781) feat: Aggregate disk information to display total, used, free, and percentage metrics in the UI
- [81f8e54](https://github.com/thevickypedia/PyObservability/commit/81f8e549fef3092d68e5c0bf6f0c613d2ea106d1) fix: Remove invalid references in exception handlers
- [ae489fd](https://github.com/thevickypedia/PyObservability/commit/ae489fd13c94e2f17b9511879fe21bbcd9efde65) style: Show memory, cpu, and disk metrics in dedicated containers - unified metrics
- [292ebdf](https://github.com/thevickypedia/PyObservability/commit/292ebdff5b37eb4fb1b8f4804c9e6ed464352c56) feat: Include an option to view all the metrics in one view
- [f27da8a](https://github.com/thevickypedia/PyObservability/commit/f27da8ab58cc6a9305acfcb123cef26504155efa) chore: Update release notes for v1.3.0

v1.3.0 (12/06/2025)
-------------------
- [c942f33](https://github.com/thevickypedia/PyObservability/commit/c942f331cc62846d1195ff37ad26c12e54d9dd3c) chore: Release ``v1.3.0``
- [a4ebd19](https://github.com/thevickypedia/PyObservability/commit/a4ebd19a2949bb7e476756d904f243ca4912438b) docs: Remove stale labels from README.md
- [ffd8db6](https://github.com/thevickypedia/PyObservability/commit/ffd8db6eb15ce5bfde19c65bcb94e4bb6ffa8e58) feat: Rebuild all the table headers instead of soft reset when sorting is ended
- [cabfbdf](https://github.com/thevickypedia/PyObservability/commit/cabfbdf0ad59ed3f34523f589743c1f4736f4c67) feat: Reset and prevent sort with a tiny reset button
- [da56291](https://github.com/thevickypedia/PyObservability/commit/da562919343b0fa3520d0b40cb537aba8d102c5d) style: Maintain sorted columns as sorted
- [bdcb812](https://github.com/thevickypedia/PyObservability/commit/bdcb81294adf47fc97b89eb84bc04232405c7620) feat: Make table headers sortable
- [43a4370](https://github.com/thevickypedia/PyObservability/commit/43a4370155ebdbadb343726ce40e232bbe03938e) fix: Fix failing healthchecks for dockerizer runs
- [a061b2b](https://github.com/thevickypedia/PyObservability/commit/a061b2b3c12009fdcc9fa9f2faef4555caab9f5a) chore: Update release notes for v1.2.0

v1.2.0 (11/29/2025)
-------------------
- [a90557d](https://github.com/thevickypedia/PyObservability/commit/a90557d97a4ad730066a54d13b97f1c264a8bdb9) chore: Release v1.2.0
- [1aec808](https://github.com/thevickypedia/PyObservability/commit/1aec8086126ba1f94b005e7cbb42aa0cf9a77923) ci: Add a dependency for pre-commit before pypi-publish
- [02ac6d9](https://github.com/thevickypedia/PyObservability/commit/02ac6d94c35c41b1d5fe18dea4417a897237edc6) refactor: Move docker related files into a dedicated directory
- [846c4a1](https://github.com/thevickypedia/PyObservability/commit/846c4a1ab9d38a5251d060352569927b580680f9) docs: Update README.md
- [25c0ef2](https://github.com/thevickypedia/PyObservability/commit/25c0ef2045f2f67ecd953cd4bb8abeee6abd4057) feat: Include an option to set timeout for UI auth
- [bc977a3](https://github.com/thevickypedia/PyObservability/commit/bc977a36bf2a3d49d2def54a01bb957856ab8b87) feat: Include a /logout endpoint in the UI
- [ddb6d87](https://github.com/thevickypedia/PyObservability/commit/ddb6d87333f174d2beb7b7253f8220944632dbfe) style: Add meta tags for favicon and apple touch icons
- [66331e6](https://github.com/thevickypedia/PyObservability/commit/66331e6a5fa3e7b498b5159c729d0cdaafa9d869) lint: Make linter happy
- [4a2689a](https://github.com/thevickypedia/PyObservability/commit/4a2689aea84bfad11ec5687bb95337b5fae68fd4) ci: Run linter through GHA on every push
- [71c2dd8](https://github.com/thevickypedia/PyObservability/commit/71c2dd87c422312d4a368401fba1986358c72e29) chore: Update release notes for v1.1.0

v1.1.0 (11/29/2025)
-------------------
- [2e061e4](https://github.com/thevickypedia/PyObservability/commit/2e061e4572f5dd798503c7fb81c026210983149a) chore: Release v1.1.0
- [d35f7ec](https://github.com/thevickypedia/PyObservability/commit/d35f7ec9e687a44f1651fba520b11ccc29db265b) feat: Allow custom logs directory
- [34e1aa7](https://github.com/thevickypedia/PyObservability/commit/34e1aa77d940c0955a995389727fd88247b87efb) docs: Update documentation
- [947fb77](https://github.com/thevickypedia/PyObservability/commit/947fb77e8870a001d7cb12403a6a18795bc501e3) fix: Setup a fallback for YQ_VERSION
- [7139a56](https://github.com/thevickypedia/PyObservability/commit/7139a56af0976b5c2141623d52357922b9383262) fix: Reset environment variables in docker GHA
- [b2f8783](https://github.com/thevickypedia/PyObservability/commit/b2f87835cb10b3e7625047a5893086fd1e483d61) fix: Make docker repo name lowercase in GHA
- [3e1774e](https://github.com/thevickypedia/PyObservability/commit/3e1774ecdb6edbdd33b0d3cbb12c399d7e070c7d) ci: Add a GHA workflow for docker publish
- [17d793f](https://github.com/thevickypedia/PyObservability/commit/17d793ffe793dfd732f54cad389e8f9bee561ba4) feat: Automatically install compatible YQ version during docker build
- [da46ec2](https://github.com/thevickypedia/PyObservability/commit/da46ec20d3d5643fd9018a713f59b202b9177d06) feat: Include docker setup for PyObservability
- [384e299](https://github.com/thevickypedia/PyObservability/commit/384e2995104e7c310236240c8d26b6e8b8daec9c) fix: Hide inputs in pydantic errors
- [62f48ea](https://github.com/thevickypedia/PyObservability/commit/62f48eada082a8edfdf7ca7bbfaffad302c6c8c6) fix: Reduce arg limit for CLI instantiation
- [047eaa7](https://github.com/thevickypedia/PyObservability/commit/047eaa70710cdf75122ab0ae9d418cb63fed3ebe) feat: Include a health check endpoint
- [b27f0b5](https://github.com/thevickypedia/PyObservability/commit/b27f0b5b518064266357f4b30b913340ad5bde9d) docs: Update documentation
- [a271249](https://github.com/thevickypedia/PyObservability/commit/a27124933dbce9570287d80599f4b6a4befadaf2) chore: Update project metadata
- [c329b56](https://github.com/thevickypedia/PyObservability/commit/c329b565882507e38f0e95f1a42d73c3a1b67d8b) refactor: Reset priority order for env vars
- [ce84667](https://github.com/thevickypedia/PyObservability/commit/ce846676762ce7985c610d6d86d587c6ec309fe8) chore: Update release notes for v1.0.1

v1.0.1 (11/28/2025)
-------------------
- [11b3dad](https://github.com/thevickypedia/PyObservability/commit/11b3dad9f01a8a194f36f421091b241bf46057b8) chore: Release ``v1.0.1``
- [17a7d73](https://github.com/thevickypedia/PyObservability/commit/17a7d732dcdfacb94828b0c7d5cc0d0929dc82a8) refactor: Use custom logger for uiauth module
- [81404ab](https://github.com/thevickypedia/PyObservability/commit/81404aba9edbcb7d15296a8cd52b51ccbd5b7e6a) feat: Include a lazy logger setup
- [9aa2926](https://github.com/thevickypedia/PyObservability/commit/9aa2926e9e19cf7f933f024addb5cd1da50114f8) chore: Update release notes for v1.0.0

v1.0.0 (11/28/2025)
-------------------
- [433e918](https://github.com/thevickypedia/PyObservability/commit/433e918b46eaed41c7626fc868993235047f17e4) chore: Release ``v1.0.0``
- [5004110](https://github.com/thevickypedia/PyObservability/commit/5004110cd98657dd3b48d1f9b251a4cf5b314ee6) style: Include project link and version for footer
- [2bd5d1a](https://github.com/thevickypedia/PyObservability/commit/2bd5d1a3a5d6e0f1b132b8db72f6fddd9043d6d8) style: Set ``show-cores`` checkbox to true during startup
- [71555ea](https://github.com/thevickypedia/PyObservability/commit/71555ea6b095a9ae21dc2572511428ca60b30126) feat: Add a checkbox to get all services
- [130b7ac](https://github.com/thevickypedia/PyObservability/commit/130b7ac39b392ec2ce6a2cc1de209a9d751a2751) style: Condense CPU and Memory metrics for each service to specific fields
- [488256e](https://github.com/thevickypedia/PyObservability/commit/488256e60ee0cfe57639defd5a66db09e0022671) perf: Store targets by ``base_url`` to avoid looping to identify target for each socket connection
- [0849c43](https://github.com/thevickypedia/PyObservability/commit/0849c433a6b4bddf128d8117cbb5e3aa4ffd1e42) fix: Get missing PID for service status on Linux machines
- [32bbd33](https://github.com/thevickypedia/PyObservability/commit/32bbd33c8e1f785a4befa23360c09dd8c520d177) perf: Include an option to allow custom logging config
- [de21b16](https://github.com/thevickypedia/PyObservability/commit/de21b16fc5e623691003c561d1a3d0c6e06f4583) refactor: Re-format code for CSS
- [0f9cc83](https://github.com/thevickypedia/PyObservability/commit/0f9cc8300bf7964073f83592fdf69a617c36a4eb) perf: Cleanup spinner references for per-core CPU utilization container
- [cbc572f](https://github.com/thevickypedia/PyObservability/commit/cbc572fbf1b0108cab0c8e568538285a6caf36c1) style: Extend spinners for meta tags
- [89655d1](https://github.com/thevickypedia/PyObservability/commit/89655d150af562743601e6c6ef19367f94462a49) fix: Add missing spinners for tables
- [659e381](https://github.com/thevickypedia/PyObservability/commit/659e381e43d8c52a3e6f1dbacd715d8d15ec0052) feat: Add paginator for tables in the UI
- [3ed8b32](https://github.com/thevickypedia/PyObservability/commit/3ed8b32977c8489ee014f61d11886c242a03ca28) perf: Drop oldest message in queue when full
- [6b3e7e6](https://github.com/thevickypedia/PyObservability/commit/6b3e7e6c8c5befbc3dacccd561187fa40fb8fd4d) perf: Stop connection for unreachable host after N attempts and show an error in the UI
- [f6a5400](https://github.com/thevickypedia/PyObservability/commit/f6a5400ece2877b00ddb68d0b5719c8580a3bc55) perf: Handle invalid websocket payload at transport layer
- [7785e1b](https://github.com/thevickypedia/PyObservability/commit/7785e1b85374602156c14f63545a7ba61b68f86a) refactor: Move transport layer to its own module
- [75265b5](https://github.com/thevickypedia/PyObservability/commit/75265b56b5640724950a93094174a7474cbd4ba1) perf: Gather metrics **ONLY** for the selected target
- [75a5b53](https://github.com/thevickypedia/PyObservability/commit/75a5b53a11ec6233f4c59e9350b9fdf415529c28) chore: Update release notes for v0.1.0

v0.1.0 (11/27/2025)
-------------------
- [a6c08cb](https://github.com/thevickypedia/PyObservability/commit/a6c08cbd3c83080dd6a1ae6281c9da41873d707f) chore: Release ``v0.1.0``
- [5b90baf](https://github.com/thevickypedia/PyObservability/commit/5b90baf4ee3e0bbd54eb693fcc87b61af344f497) chore: Log payload generated time
- [4ea1e0a](https://github.com/thevickypedia/PyObservability/commit/4ea1e0a3bad0ad3bb340d9e9c48ffdd753b1fbc5) style: Improve service level metrics' display
- [9fa9c7f](https://github.com/thevickypedia/PyObservability/commit/9fa9c7fdc51336723e52240037a62a5f7e306cf7) feat: Include a reconnect loop around fetch metrics
- [85e5456](https://github.com/thevickypedia/PyObservability/commit/85e545622529594b885ae24dfc22ffee2cf14b12) perf: Handle streaming response from the server without making redundant API calls
- [e0f4a46](https://github.com/thevickypedia/PyObservability/commit/e0f4a46d66ed6e82f636c1ac4fafe9d03dec77be) perf: Auto-generate table headers for disks, pyduisk, and certificates
- [e30d3c5](https://github.com/thevickypedia/PyObservability/commit/e30d3c565190bc375cc6a030bd50663f32750c71) lint: Make linter happy
- [ea7e4cf](https://github.com/thevickypedia/PyObservability/commit/ea7e4cfeda082364d29ab2af248aa49faad9c548) style: Display certificates' information in a table
- [6551091](https://github.com/thevickypedia/PyObservability/commit/65510912c1fc50ad24ad93cc744d55a8c41dd544) perf: Create all coroutines in a list and run them concurrently
- [43d0a86](https://github.com/thevickypedia/PyObservability/commit/43d0a86489c01484e3c526a9a7d93ec7dd3c1767) style: Group individual elements for system, ip, and processor info to one meta tag
- [f49f7ed](https://github.com/thevickypedia/PyObservability/commit/f49f7edbeab41f93c57121b59dee81c24f335d1f) style: Make all meta cards consistent
- [82bdaf5](https://github.com/thevickypedia/PyObservability/commit/82bdaf59ec8ea1405ed98269d364bc563c950598) style: Add pretext for CPU and GPU names
- [b715a75](https://github.com/thevickypedia/PyObservability/commit/b715a757f146261cd47087543e605cb80bbe54b7) style: Avoid cluttering at the top row of the UI
- [062f19d](https://github.com/thevickypedia/PyObservability/commit/062f19dc23dc115ec3c4aa8f18077c327213814a) refactor: Remove unnecessary ``||`` in disk metrics
- [4651ac5](https://github.com/thevickypedia/PyObservability/commit/4651ac518f0877667764bb820976b43d950b5916) feat: Update UI to include all information sent by the API
- [f8f8aea](https://github.com/thevickypedia/PyObservability/commit/f8f8aea1e181a9be65c1f8b179529d794423f347) refactor: Simplify individual API calls with a single entrypoint to get system resources as a ``StreamingResponse``
- [045fb48](https://github.com/thevickypedia/PyObservability/commit/045fb4859dcb9994cbe4ab2aa07b87089a2f1e93) chore: Update release notes for v0.0.3

v0.0.3 (11/25/2025)
-------------------
- [24a15bf](https://github.com/thevickypedia/PyObservability/commit/24a15bfd9bee2cfa5024997a66c2d3e2d1b20eb7) chore: Release ``v0.0.3``
- [546be8d](https://github.com/thevickypedia/PyObservability/commit/546be8d80edf00211a09a042eb4d39cca247c7f7) refactor: Move "NO DATA" propagation to the UI instead of rendering it from the API
- [7448b3d](https://github.com/thevickypedia/PyObservability/commit/7448b3dd240b445273472b89b4870588a113247e) chore: Update release notes for v0.0.2

v0.0.2 (11/25/2025)
-------------------
- [8a98ac1](https://github.com/thevickypedia/PyObservability/commit/8a98ac12547f882cb9e54821c3c0589e4aee1d28) chore: Release ``v0.0.2``
- [f1c43c9](https://github.com/thevickypedia/PyObservability/commit/f1c43c9bd1702d855e9b5a0c0d4213b66305112e) fix: Avoid potential attribute errors
- [9f8120c](https://github.com/thevickypedia/PyObservability/commit/9f8120c1fcb3bef8be254414048ceffeb1692502) perf: Improve alias choices
- [f40d302](https://github.com/thevickypedia/PyObservability/commit/f40d30208b3991029babe8b0daea42501a181636) chore: Update release notes for v0.0.1

v0.0.1 (11/25/2025)
-------------------
- [8b0f494](https://github.com/thevickypedia/PyObservability/commit/8b0f4940042050830db026228725d959f8a75b8d) chore: Release ``v0.0.1``
- [15d2720](https://github.com/thevickypedia/PyObservability/commit/15d2720b9bd9e1b9aaaae975cba885a283159f7c) docs: Update README.md
- [217aa5a](https://github.com/thevickypedia/PyObservability/commit/217aa5a95d7c88aafaca1e5fda7391cb898b4792) feat: Make env vars accept alias choices
- [bf831db](https://github.com/thevickypedia/PyObservability/commit/bf831db0dab4cfe36da2774e52c712c03905122c) revert: Default factory for pydantic env config
- [fd43528](https://github.com/thevickypedia/PyObservability/commit/fd435287196067dbfea4844a856387e0ba790944) feat: Make env vars case in-sensitive along with multiple options
- [3208d29](https://github.com/thevickypedia/PyObservability/commit/3208d2934ebedd8269b139ddf864c4291ba76c31) feat: Improve security for observability hosting with UI auth
- [5786768](https://github.com/thevickypedia/PyObservability/commit/5786768e3a086727fecf9fceca55af1652fa14bf) chore: Update release notes for v0.0.0a2
- [8d12f2e](https://github.com/thevickypedia/PyObservability/commit/8d12f2e5c3ad6aca290e5123480b23f30608ad6a) chore: Release ``v0.0.0a2``
- [dac0fdf](https://github.com/thevickypedia/PyObservability/commit/dac0fdf78e22755bc696cd11119b8368ed1bf0cb) fix: Avoid attribute error for env_file open
- [bbc3d26](https://github.com/thevickypedia/PyObservability/commit/bbc3d26916418ee6f59cd1ea7aed65d6462dca28) fix: Fix CLI entrypoint function
- [f2e3c8c](https://github.com/thevickypedia/PyObservability/commit/f2e3c8c7e565651fa60cee8fb93e1fe9622559bd) feat: Enable CLI through pip commands
- [87d328f](https://github.com/thevickypedia/PyObservability/commit/87d328f0e5b154089be759f8a38a2c1e43ea45bd) feat: Create an env loader to support different file types like ``yaml``, ``json`` and plaintext
- [735bc7e](https://github.com/thevickypedia/PyObservability/commit/735bc7eb77969d35675d91bed4edf29c0b54aabd) feat: Include CLI functionality
- [2126e24](https://github.com/thevickypedia/PyObservability/commit/2126e245aa8ef8cba1f34c30eac59dd494d99ea3) refactor: Allow env vars to be sent during instantiation
- [c7fcea5](https://github.com/thevickypedia/PyObservability/commit/c7fcea507f487919742002e587ef26236f926fa6) lint: Run linter
- [f394ed8](https://github.com/thevickypedia/PyObservability/commit/f394ed8b0b3c94a6fac789fac20b8659455b87dd) feat: Onboard ``pydantic`` to load and parse env vars
- [d84e788](https://github.com/thevickypedia/PyObservability/commit/d84e7886bffd1db348a26d29e9515968b0b76598) chore: Update release notes for v0.0.0a1
- [ed65493](https://github.com/thevickypedia/PyObservability/commit/ed654937a9f01de6ffbe2088b0a32ccf6874cb1e) chore: Release ``v0.0.0a1``
- [c06f9eb](https://github.com/thevickypedia/PyObservability/commit/c06f9ebe8c4c54aa488c4e51cc6cfd58400a676e) lint: Add a linter
- [cb303b4](https://github.com/thevickypedia/PyObservability/commit/cb303b4c46198f57a9738b963142a62b8f65af07) style: Remove quoted strings and round off floating values to 2 decimal points
- [7bc6c73](https://github.com/thevickypedia/PyObservability/commit/7bc6c73a33db182e38d9d6e45a85ca81813aa2a2) refactor: Log error messages in the backend instead of rendering it to the UI
- [2467744](https://github.com/thevickypedia/PyObservability/commit/2467744ce0ba29c4ce72f02effd9fb0cbcdace4d) style: Display docker stats as a table
- [b47dc3b](https://github.com/thevickypedia/PyObservability/commit/b47dc3b72443a744f89c142f51e7f81b124ff88c) style: Fix docker and certificate stacks being squeezed to the right
- [765fe62](https://github.com/thevickypedia/PyObservability/commit/765fe62bb78aa6f1420539a721a2baba915b33eb) ci: Add GitHub workflows to automatically upload to pypi, release, and update release notes
- [e44b2a8](https://github.com/thevickypedia/PyObservability/commit/e44b2a851f1bf982e0d91dfda3d79c59bc3aeefd) ci: Add basic ``pypi`` setup
- [ca248c6](https://github.com/thevickypedia/PyObservability/commit/ca248c6a8c83b17528b6bd24e2c7a680e924c682) style: Update UI to start with empty data points and update gradually
- [8d1be7f](https://github.com/thevickypedia/PyObservability/commit/8d1be7ff710e40cbdebb4babf9aa0be75d784958) perf: Stabilize CPU avg chart and improve memory safety in per-core CPU spikelines
- [f4aef70](https://github.com/thevickypedia/PyObservability/commit/f4aef70c28a109503b6ab44d6d35d702bbe20f0e) perf: Avoid overloading browser memory
- [aa45065](https://github.com/thevickypedia/PyObservability/commit/aa45065ff3982c79572cb3e1f7c9462afaf487ea) style: Avoid vertical overflow for CPU sparklines
- [7f7eb2f](https://github.com/thevickypedia/PyObservability/commit/7f7eb2f6d9dd1e758cff75cb211efd35281ce219) feat: Add a base observability page for PyNinja
- [f2aa527](https://github.com/thevickypedia/PyObservability/commit/f2aa527ffe7bd88bd05d2af3006a77a497d2c1a4) Initial commit
