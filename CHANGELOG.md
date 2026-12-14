# Changelog

## [1.3.0](https://github.com/Garulf/pyFlowLauncher/compare/v1.2.2...v1.3.0) (2026-12-14)


### Features

* expose the full V2 query to handlers ([d7a20a3](https://github.com/Garulf/pyFlowLauncher/commit/d7a20a3786b03c5e9dea5c6e4d48c3f379a97d31))
* expose the full V2 query to handlers ([6b29d05](https://github.com/Garulf/pyFlowLauncher/commit/6b29d0552934289f04ed2856c7b0595a980fb6f4))


### Bug Fixes

* rename recieve() to receive(), tidy up small logging/naming issues ([951a6de](https://github.com/Garulf/pyFlowLauncher/commit/951a6de0ad859193a319cdeac803c747f5b4392c))


### Documentation

* document the V2 query argument ([34a7b7a](https://github.com/Garulf/pyFlowLauncher/commit/34a7b7ac3b667fd6d5919c4d5958e742d79afeaf))
* use Query in the examples ([e2f0e4c](https://github.com/Garulf/pyFlowLauncher/commit/e2f0e4c9ef4073d7ace991fe2f138fadd6dd051f))

## [1.2.2](https://github.com/Garulf/pyFlowLauncher/compare/v1.2.1...v1.2.2) (2026-10-09)


### Bug Fixes

* omit result from V2 cancel error replies ([#53](https://github.com/Garulf/pyFlowLauncher/issues/53)) ([43eea8d](https://github.com/Garulf/pyFlowLauncher/commit/43eea8dc723654e4a198939643350eb1c25f8f5c)), closes [#52](https://github.com/Garulf/pyFlowLauncher/issues/52)

## [1.2.1](https://github.com/Garulf/pyFlowLauncher/compare/v1.2.0...v1.2.1) (2026-09-04)


### Bug Fixes

* match exception handlers by MRO, not exact class ([ae44644](https://github.com/Garulf/pyFlowLauncher/commit/ae4464446f6bc00a660c279d8291f04f33acaec4)), closes [#46](https://github.com/Garulf/pyFlowLauncher/issues/46)

## [1.2.0](https://github.com/Garulf/pyFlowLauncher/compare/v1.1.2...v1.2.0) (2026-08-30)


### Features

* Api.invoke sends commands on V2, raises NotSupportedError on V1 ([dd89c31](https://github.com/Garulf/pyFlowLauncher/commit/dd89c31756282e72278d5dc22d2f9336735d03cd))
* builders return inert Command values on Api ([dd89c31](https://github.com/Garulf/pyFlowLauncher/commit/dd89c31756282e72278d5dc22d2f9336735d03cd)), closes [#41](https://github.com/Garulf/pyFlowLauncher/issues/41)
* built-in context_menu rebuilds Results stored in context_data ([dd89c31](https://github.com/Garulf/pyFlowLauncher/commit/dd89c31756282e72278d5dc22d2f9336735d03cd))
* commands API redesign ([#42](https://github.com/Garulf/pyFlowLauncher/issues/42)) ([dd89c31](https://github.com/Garulf/pyFlowLauncher/commit/dd89c31756282e72278d5dc22d2f9336735d03cd))
* export Command from package root ([dd89c31](https://github.com/Garulf/pyFlowLauncher/commit/dd89c31756282e72278d5dc22d2f9336735d03cd))
* Result.add_action accepts a Command ([dd89c31](https://github.com/Garulf/pyFlowLauncher/commit/dd89c31756282e72278d5dc22d2f9336735d03cd))
* yielded Command is emitted as the response action ([dd89c31](https://github.com/Garulf/pyFlowLauncher/commit/dd89c31756282e72278d5dc22d2f9336735d03cd))


### Bug Fixes

* forward api commands returned from action methods on V2 ([dd89c31](https://github.com/Garulf/pyFlowLauncher/commit/dd89c31756282e72278d5dc22d2f9336735d03cd))
* serialize objects exposing to_json in JSON-RPC output ([dd89c31](https://github.com/Garulf/pyFlowLauncher/commit/dd89c31756282e72278d5dc22d2f9336735d03cd))
* strip the Flow.Launcher. namespace in Api.invoke ([dd89c31](https://github.com/Garulf/pyFlowLauncher/commit/dd89c31756282e72278d5dc22d2f9336735d03cd))

## [1.1.2](https://github.com/Garulf/pyFlowLauncher/compare/v1.1.1...v1.1.2) (2026-08-30)


### Bug Fixes

* strip the Flow.Launcher. namespace when forwarding built-in actions ([#39](https://github.com/Garulf/pyFlowLauncher/issues/39)) ([c0dafdd](https://github.com/Garulf/pyFlowLauncher/commit/c0dafdd6dfdd66db250db781b167d6ed76d31675))

## [1.1.1](https://github.com/Garulf/pyFlowLauncher/compare/v1.1.0...v1.1.1) (2026-08-25)


### Bug Fixes

* forward built-in Flow.Launcher.* actions back to the host ([#36](https://github.com/Garulf/pyFlowLauncher/issues/36)) ([7ea0738](https://github.com/Garulf/pyFlowLauncher/commit/7ea0738eec57c0225d21b8b32c9c904ae1ac8dcb))

## [1.1.0](https://github.com/Garulf/pyFlowLauncher/compare/v1.0.2...v1.1.0) (2026-07-13)


### Features

* honor $/cancelRequest by cancelling the in-flight task ([#30](https://github.com/Garulf/pyFlowLauncher/issues/30)) ([2cdbbfd](https://github.com/Garulf/pyFlowLauncher/commit/2cdbbfd0a6fa7680a3510abe9bcd18661591acea))


### Bug Fixes

* do not leak the action keyword into the v2 query search string ([#31](https://github.com/Garulf/pyFlowLauncher/issues/31)) ([1a1e31c](https://github.com/Garulf/pyFlowLauncher/commit/1a1e31c477287a34bd1ac9a5a7c6fa1ad43b215e))

## [1.0.2](https://github.com/Garulf/pyFlowLauncher/compare/v1.0.1...v1.0.2) (2026-07-10)


### Bug Fixes

* unwrap action parameters and capture query settings in v2 protocol ([342574f](https://github.com/Garulf/pyFlowLauncher/commit/342574ff54bef0b0333970cefb273f2a7dc879c3))
* unwrap action parameters and capture query settings in v2 protocol ([#27](https://github.com/Garulf/pyFlowLauncher/issues/27)) ([0f9c100](https://github.com/Garulf/pyFlowLauncher/commit/0f9c10057d499f8fdd3947ff81c7c19171cb06bb))

## [1.0.1](https://github.com/Garulf/pyFlowLauncher/compare/v1.0.0...v1.0.1) (2026-07-09)


### Miscellaneous Chores

* release 1.0.1 ([012a949](https://github.com/Garulf/pyFlowLauncher/commit/012a9497f4431ec3a9bc78dfe3a440271a3292ff))

## [1.0.0](https://github.com/Garulf/pyFlowLauncher/compare/v0.10.0...v1.0.0) (2026-07-09)


### Features

* add api.fuzzy_search() with V2 host call and V1 local fallback ([d01b62e](https://github.com/Garulf/pyFlowLauncher/commit/d01b62ed93922aad37f8225c970f558122d2c39f))
* add Launcher class with V1/V2 protocol support ([4cb8686](https://github.com/Garulf/pyFlowLauncher/commit/4cb8686c1b79be6e90c209021f26dd68a75b40c8))
* add Launcher class with V1/V2 protocol support and DI into Plugin ([6adff26](https://github.com/Garulf/pyFlowLauncher/commit/6adff2692d3d69673d5c65e07cd014e08a17be5f))


### Bug Fixes

* add from __future__ import annotations to response.py for Python 3.8 compat ([2b28a5b](https://github.com/Garulf/pyFlowLauncher/commit/2b28a5bf768dc0b4651697dbf55a15d631a77895))
* address code review findings in Launcher implementation ([db188b4](https://github.com/Garulf/pyFlowLauncher/commit/db188b466239bb8e60653172fd0a6b95a6eba5e4))
* address code review findings in V2 protocol and launcher ([c50a56d](https://github.com/Garulf/pyFlowLauncher/commit/c50a56d3f7da256522ede59ac6f48b61548731cf))
* correct V2 protocol request parsing and response format ([ce01c8a](https://github.com/Garulf/pyFlowLauncher/commit/ce01c8a022bade1986d43afad30f2410fe357607))
* **lint:** remove unused asyncio and sys imports from launcher.py ([469e505](https://github.com/Garulf/pyFlowLauncher/commit/469e505a45542f9c70661017957f87234902a5cb))
* **lint:** wrap long line in exception handler response ([da00d55](https://github.com/Garulf/pyFlowLauncher/commit/da00d556e729d270d6de5520c91ec58380a66b9d))
* **tests:** add __future__ annotations for Python 3.8/3.9 compat ([2f4521d](https://github.com/Garulf/pyFlowLauncher/commit/2f4521da65930b5cbed5d7d4aa8154f2f588fd42))
* **tests:** make unmatched-id log test work on pytest &lt; 9 ([a29f645](https://github.com/Garulf/pyFlowLauncher/commit/a29f645b592fb91b376415ead886c76575ff4453))


### Miscellaneous Chores

* release 1.0.0 ([76736e1](https://github.com/Garulf/pyFlowLauncher/commit/76736e1c8b2c77cac035eb0ba73a92b9fa9b71e0))
