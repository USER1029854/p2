# Audit Worklist — ready-to-audit candidates

Every entry below is a contract worth auditing, with its addresses and what to look at. Confirmed on-chain (approvers, balance, code, verified-status, creation, proxy→impl, owner) during research; **these are leads, not findings** — you prove reachability.

**Priority:** **P1** = unwatched + live authority (start here) · **P2** = known-incident / unpatched path · **P3** = watched but bounty-payable / deprecated-but-funded (many eyes — lower odds).
**"approvers"** = distinct funded wallets holding a standing ERC-20 allowance to the contract (a lower bound). **🕳 = unverified source** (unreadable = unwatched). Chain IDs: ETH=1, ARB=42161, BASE=8453, BNB=56.

---

# P1 — Unwatched, live authority (audit first)

## 1. Unverified multichain sink `0xc1d13492`
- **Address:** `0xc1d13492285eb664951e201bf7c80c7c6318a1b5` — **Ethereum + Arbitrum** (same address)
- **Source:** 🕳 unverified on both chains · **Balance:** ~48 ETH · **Approvers:** 122+ · **Created:** 2026-06-11 · **EIP-1967:** not a 1967 proxy
- **Shape:** 7 (arbitrary external call on standing approvals) / 2
- **Audit:** decompile the 4.6KB bytecode; find the `transferFrom` / low-level `call` path; determine who can trigger a pull against the 122 approvals; check for an owner/privileged mover. Holds approvals in USDC/USDT/WETH/DAI/WBTC.

## 2. Unverified multichain sink `0xbc1d9760`
- **Address:** `0xbc1d9760bd6ca468ca9fb5ff2cfbeac35d86c973` — **Ethereum + Arbitrum**
- **Source:** 🕳 unverified both · **Code:** 22.1KB · **Approvers:** 61 · **Created:** 2025-12-17
- **Shape:** 7 · **Audit:** large unreadable contract holding approvals on two chains — decompile, map the spend path and access control.

## 3. Unverified multichain sink `0x8157a9d6`
- **Addresses:** `0x8157a9d65807521fbb8db8f37eeecefdd247e9b1` (ETH + ARB) · Base sibling `0x57df6092665eb6058de53939612413ff4b09114e` (same 1,610-byte code)
- **Source:** 🕳 unverified on all three · **Approvers:** 170 · **Created:** 2025-07-14
- **Shape:** 7 / 2 · **Audit:** small contract (1.6KB) → quick to decompile; likely a thin forwarder/pull helper — check the caller-controlled target/calldata.

## 4. Unverified Base-native sinks
- **Addresses (Base):** `0xe1f8cd9ac4e4a65f54f38a5cdafca44f6dd68b53` (24.5KB, 51 approvers) · `0xbf849d99e3182cb9c8654c797d404c339d93b146` (21.4KB, 21) · `0x698cb2b6dd822994581fea6ea4fc755d1363a92f` (9.9KB, 18) · `0xcaf22ce31298cf2bf1d152862f80216478ad7c67` (23.8KB, 13)
- **Source:** 🕳 unverified · **Shape:** 7 · **Audit:** decompile; Base-native, no source anywhere — pure unwatched authority.

## 5. Fresh custom "Vault" (Arbitrum) `0x0d9d44b6`
- **Address:** `0x0d9d44b6d55f0413c9fd168e78e9e2aab794bfbd` (ARB)
- **Source:** ✅ verified (`Vault`) · **Approvers:** 124 (top ARB sink) · **Created:** 2026-04-03 · **Owner:** `0x84d28ffb4bdccfe39038cb2370c91aed64f409ae`
- **Shape:** 4 (share/withdraw accounting) / 7 · **Audit:** non-standard interface (no `asset()`/`want()`); read the deposit/withdraw math and any owner-privileged fund path.

## 6. RangoDiamond (bridge aggregator) `0x69460570`
- **Address:** `0x69460570c93f9de5e2edbc3052bf10125f0ca22d` (ETH; same address multichain) · **impl facet:** `0xad3bc44db7208a14905b10ba61a5b3971e5be5ae` (`RangoChainFlipFacet`)
- **Source:** ✅ · **Approvers:** 124 · **Shape:** 7
- **Audit:** the obscure LiFi/Socket sibling. Enumerate facets (`facets()` loupe); find any facet that forwards caller-supplied `target`/calldata while pulling an approved token. Fingerprint the **facet set**, not the diamond.

## 7. Vanity Diamond `0xb300000b`
- **Address:** `0xb300000b72deaeb607a12d5f54773d1c19c7028d` (ETH) · **impl:** `0x7ec117ed6e17a0e8eb643d9d3864081090b41b59` (🕳 unverified impl)
- **Approvers:** 61 · **Shape:** 7 · **Audit:** diamond whose implementation is unverified — decompile the impl; same arbitrary-call-on-approvals question as Rango.

## 8. caWBTC — exotic-fiat Compound fork (Ethereum)
- **Comptroller (Unitroller):** `0x0b9af1fd73885ad52680a1aeaa7a3f17ac702afa`
- **Oracle (`ChainlinkPriceOracle`):** `0xfba2712d3bbcf32c6e0178a21955b61fe1ff424a` · **oracle owner (sets feeds):** `0x6c15e4bc44cc5674b1d7956d0e9596d2e509ed24` · **Created:** ~2025-03-19
- **Shape:** 3 / 4 / 6 · **Audit:** it lends against **illiquid wrapped-fiat** underlyings. Verify each market's configured price feed is a real, live, non-stale Chainlink feed (especially wARS/wBRL/wMXN/wCOP/UXD/LAC/RPC); check empty-market / first-depositor share rounding; check the oracle owner can't set a market's price to a favorable constant.
- **12 markets (gToken → underlying):**
  | market | address | underlying |
  |---|---|---|
  | caWBTC | `0xda5928d59ece82808af2cbbe4f2872fea8e12cd6` | WBTC `0x2260fac5e5542a773aa44fbcfedf7c193bc2c599` |
  | caUSDC | `0xc3ad34de18b59a24bd0877e454fb924181f09c8f` | USDC `0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48` |
  | caUSDT | `0x0f864a3e50d1070adde5100fd848446c0567362b` | USDT `0xdac17f958d2ee523a2206206994597c13d831ec7` |
  | caETH | `0xbaa6bc4e24686d710b9318b49b0bb16ec7c46bfa` · `0x37de57183491fa9745d8fa5dcd950f0c3a4645c9` | native ETH |
  | caUXD | `0x98ac8ac56d833bd69d34f909ac15226772fac9aa` | UXD `0x0f6011f7dbc40c17ece894b1147f4ecfa712b600` |
  | caLAC | `0x0568f6cb5a0e84faca107d02f81ddeb1803f3b50` | LAC `0x0df3a853e4b604fc2ac0881e9dc92db27ff7f51b` |
  | caRPC | `0xf61159b4a0ee5b1615c9afb3da38111043344c32` | RPC `0xed025a9fe4b30bcd68460bca42583090c2266468` |
  | **caWARS** | `0xf80eeec09f417fa7fcc4a848ef03af9df2658d7b` | wARS `0x0dc4f92879b7670e5f4e4e6e3c801d229129d90d` |
  | **caWBRL** | `0x93d9ddeebf3b5dbf7d7dfc04d3804ce5450987c8` | wBRL `0xd76f5faf6888e24d9f04bf92a0c8b921fe4390e0` |
  | **caWMXN** | `0x59b8022f431c7f00ef4894895c2f6bb1986f9acc` | wMXN `0x337e7456b420bd3481e7fa61fa9850343d610d34` |
  | **caWCOP** | `0xe9b369ee5a75a71d2981e5fcb4b5011293cf8fdb` | wCOP `0x8a1d45e102e886510e891d2ec656a708991e2d76` |

## 9. Planet Finance — Compound fork (BNB) — re-exploitation
- **Oracle (`UniswapAnchoredView`, reads live PancakeSwap reserves):** `0xe235ee21299b232b13e9a119e553cc5d8a56cd0c` · **owner:** `0xfd525f21c17f2469b730a118e0568b4b459d61b9` · anchorPeriod 1800s
- **Shape:** 3 (spot-manipulable TWAP) + 6 · **Context:** Mar-2026 oracle-manipulation attack **failed only on out-of-gas** → path presumed unpatched.
- **Priority = the TWAP-priced markets (attacker moves the pool in-tx):**
  | market | gToken | **pool (uniswapMarket)** | token |
  |---|---|---|---|
  | **gAQUA** (attack path) | `0x2f5d7a9d8d32c16e41af811744db9f15d853e0a5` | **AQUA/WBNB** `0x03028d2f8b275695a1c6afb69a4765e3666e36d9` | AQUA `0x72b7d61e8fc8cf971960dd9cfa59b8c829d91991` |
  | gGAMMA | `0x0c6dd143f4b86567d6c21e8ccfd0300f00896442` & `0xcd221e1504442671671d3330cb8e916a5edc3fc7` | **GAMMA/WBNB** `0x7cde1a8ee90e7b03fbd554dfea9c341326719f0f` | GAMMA `0xb3cb6d2f8f2fde203a022201c81a96c167607f15` |
- **Shape-6 markets (configured pool = `address(0)`):** gFRAX `0xc73009ceecf7a11da93d1472211486bb883beb40`, gBNBx `0xe39fa6154cce2f859bc6976cd19a0d49f4962428`
- **Note:** the other 12 markets are REPORTER-priced (lower priority). Comptroller/Unitroller not resolved (getter reverts) — resolve via bscscan.
- **Audit:** reproduce the reserve-manipulation → borrow inflation on gAQUA/gGAMMA; confirm whether patched since March.

## 10. AstherusVault (Arbitrum) `0x9e36cb86`
- **Address:** `0x9e36cb86a159d479ced94fa05036f235ac40e1d5` (proxy) · **impl:** `0x896a363007ba67f677eb2d1e8cc00f8b61697d1a` (`AstherusVault`) · **Balance:** **1,345 ETH** · **Created:** 2025-04-03
- **Shape:** 4 · **Audit:** 1,345 ETH behind one vault with a thin approver set (few eyes); read deposit/withdraw/settlement and privileged withdrawal.

## 11. AvocadoLending (Arbitrum) `0xff27baee`
- **Address:** `0xff27baee76495a33caed3c7cad31e404034b8911` · **owner:** `0xbc4cc0e2e6fabde102c25eb7749ebf0257dc1603` · **Created:** 2026-05-01
- **Shape:** 2 / 7 (delegated spend) · **Audit:** Instadapp Avocado smart-wallet lending — check the delegation/module authority (who can move funds on behalf of the wallets), the "Safe-module wildcard" family.

## 12. Base VaultV2 `0xbeeff249`
- **Address:** `0xbeeff2490feffa212fac2f6553682c219e6a8845` (Base) · **Source:** ✅ `VaultV2` (the "beeff…" vanity points to Beefy-family — confirm)
- **Shape:** 4 · **Audit:** ERC-4626-style vault; `totalAssets` off a donatable balance, first-depositor rounding, withdraw allowance when caller≠owner.

## 13. TokenApprove — ancient approve-proxy `0x40aa958d`
- **Address:** `0x40aa958dd87fc8305b97f2ba922cddca374bcd7f` (ETH) · **Source:** ✅ `TokenApprove` · **Approvers:** 268 · **Created:** 2022-03-18
- **Shape:** 7 · **Audit:** OpenOcean/O3-style allowance target still holding 268 live approvals since 2022 — check who the authorized callers are and whether any is upgradeable/compromisable.

## 14. Conduit `0x1e004978`
- **Address:** `0x1e0049783f008a0085193e00003d00cd54003c71` (ETH; verified on ETH+ARB) · **Approvers:** 322
- **Shape:** 7 / 1 · **Audit:** 322 approvers behind a settlement "conduit"; check whether settlement is gated on a signature (EIP-712 field coverage / signer origin) and the pull path.

## 15. BatchZeroTokenFromTo `0xd46e9950`
- **Address:** `0xd46e9950f36ec60e805a5f61e0bd955a90b8f125` (ARB) · **Approvers:** 25
- **Shape:** 7 · **Audit:** the name is the mechanism — a batch `transferFrom(from,to)` executor over approvals; check whether `from` is caller-controlled without authorization.

## 16. RelayDepository `0x4cd00e38`
- **Address:** `0x4cd00e387622c35bddb9b4c962c136462338bc31` — ETH (🕳 unverified, 985 approvers, ~12 ETH) · ARB/Base (✅ verified as `RelayDepository`)
- **Shape:** 7 / 2 · **Audit:** read the verified ARB/Base source to understand the ETH deployment; Relay Protocol bridge deposit — check the deposit→release accounting and any caller-asserted fields. (Relay is semi-watched.)

## 17. Misc routers/bridges (verified, lower approver counts)
- **Bridge2** ARB `0x2df1c51e09aecf9cacb7bc98cb1742757f163df7` (29) · **Router** ARB `0x7452c558d45f8afc8c83dae62c3f8a5be19c71f6` (53, 2023-07) · **Router** Base `0xcf77a3ba9a5ca399b7c97c74d54e5b1beb874e43` (16) · **ERC1967Proxy** ARB `0xe35e9842fceaca96570b734083f4a58e8f7c5f2a` (61) — **Shape:** 7 — read source, map the pull/forward path.

---

# P2 — Known incident / unpatched path

## 18. Level Finance ReferralControllerV2 (BNB) — shape 5
- **Proxy:** `0x977087422C008233615b572fBC3F209Ed300063a` · **impl:** `0x0e6d6c8d7604a7ef4948bbf421c4a031d9eeddb2` · **ProxyAdmin:** `0x8f886b4b10344289cead777953f95fa0317bcd33` · **owner/distributor:** `0x6023c6afa26a68e05672f111fdbb1de93cbac621` · **LVL token:** `0xb64e280e9d1b5dbec4accedb2257a87b400db149`
- **Audit:** `claimMultiple` epoch-reuse (no per-epoch dedup) drained ~$1M in 2023 via a post-audit upgrade; **verify the current impl is patched** and whether epochs are still funded.

## 19. Multichain / Anyswap routers (ETH) — dead authority
- **Router V4:** `0x6b7a87899490EcE95443e979cA9485CBE7E71522` · **Router V7:** `0x765277EebeCA2e31912C9946eAe1021199B39C61`
- **Shape:** 7 / bridge · **Context:** Multichain collapsed 2023 (MPC keys compromised); wallets **still approve** these dead routers (V4: 478/yr, V7: 131/yr). **No team/bounty** — a confirmed live-pull here is a public-warning / revocation situation, not a report. Audit whether the compromised privileged path can still `transferFrom` the standing approvals.

---

# P3 — Watched but bounty-payable / deprecated-but-funded (lower odds, many eyes)

## 20. LiFiDiamond (ETH, multichain) — active Immunefi
- `0x1231DEB6f5749EF6cE6943a275A1D3E7486F4EaE` · owner `0x55117ecCc867dB72Aeb25f728cCf57C3C3B4fAee` · re-exploited 2022 **and** 2024. **Audit only newly added facets** (the shell is heavily watched).

## 21. Socket Gateway (ETH, multichain) — Immunefi
- `0x3a23F943181408EAC424116Af7b7790c94Cb97a5` · owner `0xb0BBff6311b7F245761A7846d3Ce7B1b100C1836` · drained 2024 via an unverified route. **Audit newly registered routes.**

## 22. GMX V1 (ARB) — deprecated-but-funded (~$1M), GMX Immunefi
- Vault `0x489ee077994B6658eAfA855C308275EAd8097C4A` · VaultPriceFeed `0x2d68011bca022ed0e474264145f46cc4de96a002` · gov `0x718507c37aa801a4b37aae70df8b2cb0bd4674b5`. Sunset July 2025 but still holds WBTC/LINK/FRAX/WETH. Best used as the **reference implementation** — its forks (Vaultka, Mummy, Morphex, Metavault, OPX) are the real targets.

## 23. 0x ERC20Proxy (ETH) — ancient allowance target, 0x Immunefi
- `0x95E6F48254609A6ee006F7D493c8e5fB97094ceF` (2019) — deprecated proxy still saturated with WETH/USDT approvals from old users. Audit whether any authorized 0x-exchange path can still pull them.

---

## Excluded on purpose (so you don't waste time)
- **Furucombo proxy** `0x17e8Ca1b4798B97602895f63206afCd1Fc90Ca5f` — approvals live but the arbitrary-call vector was **patched** (current impl `0x86765dde…`, 2021-02-26). Only worth it if a new handler is registered.
- **Surfaced by the sweep but watched/benign — dropped after identification:** Circle CCTP `TokenMessengerV2` (`0x28b5a0e9…`), Pimlico `SingletonPaymasterV7` (`0x7777…834c`), 0x `AllowanceHolder` (`0x50c4e75a…`), Uniswap `NonfungiblePositionManager`, `CurveStableSwapNG`, Aave V3 Pool, `FluidDexT1`, MetaMask `MetaBridge`, Relay `RelayApprovalProxyV3`.

## Leads that still need address resolution (not ready — do these after)
- **GMX-v1 perp forks** (spot mark-price, shape 3): Vaultka, Mummy Finance, Morphex, Metavault.trade, OPX, El Dorado — resolve each `Vault` + `VaultPriceFeed`.
- **BNB Compound forks** (shape 3/6): Fortress, Annex, ForTube, Channels — resolve comptroller+oracle, check for spot pricing / `getPool()==0`.
- **BNB firehose** — could not be swept (no free BNB log index); the approval-graph method that produced P1 can't run on BNB with free tooling.
