# Candidate Address Dossier

Companion to `candidate-queue.md` — every candidate laid out with **all resolved addresses**: the money/authority contract, its proxy/implementation, pools, underlying tokens, owners/admins, and siblings. Addresses are **checksummed as returned by the chain**; where a value is a proxy, the implementation is given and aged separately.

**Legend:** ✅ resolved & verified on-chain this session · ⛳ gap (named, for next stage) · ⚠️ residual/caveat.
**Chains:** ETH = Ethereum (1) · ARB = Arbitrum (42161) · BSC = BNB Chain (56) · BASE = Base (8453).

---

## Cluster 1 — Standing-approval sinks & arbitrary-call routers (shape 7)

### 1.1 — 0x ERC20Proxy (ancient allowance target) ✅
| role | address | chain | notes |
|---|---|---|---|
| **allowance target (money-mover)** | `0x95E6F48254609A6ee006F7D493c8e5fB97094ceF` | ETH | created **2019-07-13**; ~0 balance; ~1yr approvals saturated (1000+/11 tokens, WETH 844 + USDT 132) |
| sibling: 0x v4 ZeroEx (current, watched) | `0xDef1C0ded9bec7F1a1670819833240f027b25EfF` | ETH | the modern system; deprioritized (watched) |

### 1.2 — LI.FI Diamond ✅ (re-exploited 2022 & 2024)
| role | address | chain | notes |
|---|---|---|---|
| **router (EIP-2535 diamond)** | `0x1231DEB6f5749EF6cE6943a275A1D3E7486F4EaE` | ETH · ARB · BASE · BSC (same address) | created ETH **2022-10-20** (blk 15788692); ~0 bal; ~1yr approvals saturated (1000+/151 tokens) |
| owner (multisig) | `0x55117ecCc867dB72Aeb25f728cCf57C3C3B4fAee` | ETH | governs facet cuts |
| ⛳ facet implementations | — | all | fingerprint the **facet set**, not the shell; each facet forwarding caller calldata/target is a vector |

### 1.3 — Socket Gateway ✅ (drained Jan 2024)
| role | address | chain | notes |
|---|---|---|---|
| **gateway (money-mover)** | `0x3a23F943181408EAC424116Af7b7790c94Cb97a5` | ETH · ARB · BASE · BSC (same address) | created ETH **2023-03-17** (blk 16848303); ~0 bal; ~1yr approvals saturated (1000+/187 tokens) |
| owner | `0xb0BBff6311b7F245761A7846d3Ce7B1b100C1836` | ETH | governs route registry |
| ⛳ registered routes | — | all | the arbitrary-call surface (Jan-2024 vector was an unverified route) |

### 1.4 — Multichain / Anyswap routers ✅ (dead authority since Jul 2023)
| role | address | chain | notes |
|---|---|---|---|
| **Anyswap Router V4** | `0x6b7a87899490EcE95443e979cA9485CBE7E71522` | ETH (also BSC/ARB/BASE) | created **2021-06-18** (blk 12657964); ~0 bal; ~1yr = 478 approvals / 8 tokens (users still approving a dead bridge) |
| **Multichain Router V7** | `0x765277EebeCA2e31912C9946eAe1021199B39C61` | ETH (also BSC/ARB/BASE) | created **2021-04-15**; ~1yr = 131 approvals / 52 tokens |
| ⛳ AnyswapV*ERC20 wrapped assets | — | per chain | mint authority held by the compromised/dead MPC |
| ⚠️ disclosure | **none — defunct project, no team/bounty** | — | route to public revocation warning, not a bounty |

### 1.5 — Furucombo proxy ⚠️ (vector patched; approvals live)
| role | address | chain | notes |
|---|---|---|---|
| **combo proxy** | `0x17e8Ca1b4798B97602895f63206afCd1Fc90Ca5f` | ETH | proxy created **2021-01-09** (blk 11618386); ~0 bal; 59 approvals / 41 tokens ~1yr |
| implementation (post-hack **fixed**) | `0x86765dde9304bea32f65330d266155c4fa0c4f04` | ETH | created **2021-02-26** (blk 11933243) — classic evil-cube vector already patched |
| ⚠️ handler/cube registry | `registry()` **gated** ("Not allowed from EOA") | ETH | residual surface = any newly-registerable handler forwarding calldata |

---

## Cluster 2 — Planet Finance (Compound/Venus fork) — shape 3 + shape 6, BNB

**Fully resolved on-chain.** The oracle is the authority; the 16 gToken markets are the movers; the **PancakeSwap pools** are what an attacker moves. Age (BNB creation-date API unavailable) is the only gap; owner/wiring confirmed live.

### Core
| role | address | notes |
|---|---|---|
| **Price oracle** (`UniswapAnchoredView`) ✅ | `0xe235ee21299b232b13e9a119e553cc5d8a56cd0c` | codesize 12,938; **anchorPeriod = 1800s**; `UniswapLib.currentCumulativePrices()` reads live `getReserves()` |
| oracle owner | `0xfd525f21c17f2469b730a118e0568b4b459d61b9` | can add/replace token configs |
| ⛳ Comptroller (Unitroller) | *unresolved* — `comptroller()`/`oracle()` revert on the gTokens (non-standard getter); resolve via bscscan or the gTokens' admin/unitroller slot | top authority contract; hand over as gap |

### The 16 markets — `gToken` / underlying / **pool** / price source
> **Priority = the TWAP-priced markets** (manipulable spot source, shape 3). REPORTER-priced markets use a Chainlink-style reporter and are lower priority.

| # | gToken | sym | underlying | **pool (uniswapMarket)** | price | flag |
|---|---|---|---|---|---|---|
| 6 | `0x0c6dd143f4b86567d6c21e8ccfd0300f00896442` | gGAMMA | GAMMA `0xb3cb6d2f8f2fde203a022201c81a96c167607f15` | `0x7cde1a8ee90e7b03fbd554dfea9c341326719f0f` (GAMMA/WBNB) | **TWAP** | 🎯 shape 3 |
| 12 | `0xcd221e1504442671671d3330cb8e916a5edc3fc7` | gGAMMA | GAMMA (same) | `0x7cde1a8ee90e7b03fbd554dfea9c341326719f0f` | **TWAP** | 🎯 shape 3 (2nd/legacy GAMMA market) |
| 13 | `0x2f5d7a9d8d32c16e41af811744db9f15d853e0a5` | gAQUA | AQUA `0x72b7d61e8fc8cf971960dd9cfa59b8c829d91991` | `0x03028d2f8b275695a1c6afb69a4765e3666e36d9` (AQUA/WBNB) | **TWAP** | 🎯 **the Mar-2026 attack path** |
| 4 | `0xc73009ceecf7a11da93d1472211486bb883beb40` | gFRAX | FRAX `0x90c97f71e18723b0cf0dfa30ee176ab653e89f40` | **`0x0000…0000`** | **TWAP** | 🚩 **shape 6: pool = address(0)** |
| 15 | `0xe39fa6154cce2f859bc6976cd19a0d49f4962428` | gBNBx | BNBx `0x1bdd3cf7f79cfb8edbb955f20ad99211551ba275` | **`0x0000…0000`** | **TWAP** | 🚩 **shape 6: pool = address(0)** |
| 0 | `0x190354707ad8221be30bf5f097fa51c9b1ebdb29` | gBNB | (native) | `0xd99c7f6c65857ac913a8f880a4cb84032ab2fc5b` | REPORTER | — |
| 1 | `0xe983cf03314830d9b4d5e87594bb50215438e19a` | gBUSD | BUSD `0xe9e7cea3dedca5984780bafc599bd69add087d56` | `0x58f876857a02d6762e0101bb5c46a8c1ed44dc16` | REPORTER | — |
| 2 | `0xb56aea60744ed5aea8f1639dd1f574b102618d46` | gUSDC | USDC `0x8ac76a51cc950d9822d68b83fe1ad97b32cd580d` | `0xd99c7f6c65857ac913a8f880a4cb84032ab2fc5b` | REPORTER | — |
| 3 | `0x045e2df638ebec29130dd3be61161cba5f00a9c8` | gUSDT | USDT `0x55d398326f99059ff775485246999027b3197955` | `0x16b9a82891338f9ba80e2d6970fdda79d1eb0dae` | REPORTER | — |
| 5 | `0x9c53267a58a54df78dad8db48a118222998c71b4` | gDAI | DAI `0x1af3f329e8be154074d8769d1ffa4ee058b1dbc3` | `0xc7c3ccce4fa25700fd5574da7e200ae28bbd36a3` | REPORTER | — |
| 7 | `0x666fa13501ce90c6f8c078313bd72f1f95197c5d` | gETH | ETH `0x2170ed0880ac9a755fd29b2688956bd959f933f8` | `0x74e4716e431f45807dcf19f284c7aa99f18a4fbc` | REPORTER | — |
| 8 | `0x2c120ca3e7ccdff2d3680953a4c984519acb8050` | gBTCB | BTCB `0x7130d2a12b9bcbfae4f2634d864a1ee1ce3ead9c` | `0x61eb789d75a95caa3ff50ed7e47b96c132fec082` | REPORTER | — |
| 9 | `0xc019728cccdc45cda6a051802878c00e563c1e78` | gAVAX | AVAX `0x1ce0c2827e2ef14d5c4f29a091d735a204794041` | `0x40afc7cbd0dc2be5860f0035b717d20afb4827b2` | REPORTER | — |
| 10 | `0x5d6c2a76fe1a117a2b0eb436a49923a01e497d79` | gCAKE | CAKE `0x0e09fabb73bd3ade0a17ecc321fd13a19e81ce82` | `0x0ed7e52944161450477ee417de9cd3a859b14fd0` | REPORTER | — |
| 11 | `0x407e49480643e338ae36612b220f0607e90429dc` | gADA | ADA `0x3ee2200efb3400fabb9aacf31297cbdd1d435d47` | `0x28415ff2c35b65b9e5c7de82126b4015ab9d031f` | REPORTER | — |
| 14 | `0x0be66da1d2e4482e95d7e4c5051eb662711aa667` | gXRP | XRP `0x1d2f0da169ceb9fc7b3144628db156f3f6c60dbe` | `0x03f18135c44c64ebfdcbad8297fe5bdafdbbdd86` | REPORTER | — |

**Note vs the DarkNavy post-mortem:** it labeled `0xcd221e15…` "gAQUA" and `0x7cde1a8e…` "AQUA/WBNB pair"; **on-chain**, `0xcd221e15…` is a **gGAMMA** market and `0x7cde1a8e…` is the **GAMMA/WBNB** pool. The true **gAQUA** market is `0x2f5d7a9d…` and the **AQUA/WBNB** pool is `0x03028d2f8b…` (token0=AQUA, token1=WBNB, confirmed). Use these.

---

## Cluster 3 — GMX-style perp forks & referral engines

### 3.1 — GMX V1 (ARB, sunset-but-funded) ✅
| role | address | notes |
|---|---|---|
| **Vault (GLP money pool)** | `0x489ee077994B6658eAfA855C308275EAd8097C4A` | created **2021-08-31** (blk 227091); still holds ~$1M+ (WBTC 5.91, LINK 11,257, FRAX 383,819, WETH 6.58, USDC/USDC.e ~285k, …) |
| **VaultPriceFeed** (shape-3 relevant) | `0x2d68011bca022ed0e474264145f46cc4de96a002` | the price path a fork typically weakens |
| gov (timelock) | `0x718507c37aa801a4b37aae70df8b2cb0bd4674b5` | — |
| ⚠️ review | watched (GMX Immunefi active) — **use as the reference impl; forks are the targets** | |

### 3.2 — Level Finance `LevelReferralControllerV2` (BSC) ✅ — shape 5
| role | address | notes |
|---|---|---|
| **referral controller (proxy)** | `0x977087422C008233615b572fBC3F209Ed300063a` | codesize 2,104; `claimMultiple` epoch-reuse (no dedup) → ~$1M drain May 2023 |
| implementation | `0x0e6d6c8d7604a7ef4948bbf421c4a031d9eeddb2` | codesize 10,006; **verify this is the patched impl** |
| ProxyAdmin | `0x8f886b4b10344289cead777953f95fa0317bcd33` | upgrade authority |
| owner / reward distributor | `0x6023c6afa26a68e05672f111fdbb1de93cbac621` | — |
| LVL token (reward asset) | `0xb64e280e9d1b5dbec4accedb2257a87b400db149` | the drained/claimed asset |
| ⛳ Level perp core (LevelPool, tranche LP) | *unresolved* | GMX-lineage → shape 3 candidate; resolve separately |

### 3.3 — GMX-fork family ⛳ (resolve `Vault` + `VaultPriceFeed`, check price source)
Vaultka (ARB) · Mummy Finance · Morphex · Metavault.trade · OPX Finance · El Dorado Exchange. Same shape as 3.1; addresses not resolved this session.

---

## Cluster 4 — Fresh-hump unaudited (index-derived) — token resolved, money contract ⛳

> DefiLlama's listed address is the **token** in every case (confirmed). The vault/bridge/engine is the named gap.

| protocol | chain | token (bookkeeping) | implementation (if proxy) | ⛳ resolve |
|---|---|---|---|---|
| **AZverse Perps** | ARB/BSC/ETH | — (unlisted) | — | Arbitrum "Asset Vault"; **partly custodial** (custodian wallets + BTC hot wallet) |
| **3F** | ETH | — | — | RWA lending pool + NAV source |
| **Avalon Superearn** | ETH | AVL `0x5c8d0c48810fd37a0a824d074ee290e64f7a8fa2` | `0x3228995749610bea00b59c44f8d1df21c14027f1` (2025-01-03); owner `0xba7468d7accd1bb2e346a003ab1713c3d8c4da6d` | the earn vault behind AVL; totalAssets/withdraw allowance |
| **ADI Bridge** | ETH | ADI `0x8b1484d57abbe239bb280661377363b03c89caea` | `0x9cb8142aebbcdc60af7c97af897a67a8f3ca71c2` (token 2025-11-20) | bridge mint/release executor |
| **Alvara** | ETH/BASE | ALVA `0x8e729198d1c59b82bd6bba579310c40d740a11c2` | `0x5669fa5a70ce0837dfca8c71eda8c9c7e3177c08` (2024-02-25) | BTS factory + a live basket; NAV component pricing |
| **SODAX / SoDEX** | ARB/BSC/ETH/BASE | SOSO `0x624e2e7fdc8903165f64891672267ab0fcb98831` (BASE) | — | settlement/mint contract |

---

## Cluster 5 — Signature/proof (shape 1) ⛳ — method + targets (no confirmed address this session)
Grep source for: EIP-712 struct hash covering fewer fields than the struct; `isValidSignature` vs a caller-supplied signer; `ecrecover` result never checked `!= address(0)`; `abi.encodePacked` over 2+ consecutive dynamic-bytes (SWC-133); discarded `staticcall` success; entrypoints like `prooflessDeposit`/`claimWithSig`. Target families: obscure intent/RFQ settlers & gasless claim relayers (CoW/UniswapX/1inch-Fusion **forks**), airdrop/points claim distributors, permit-zap routers, LayerZero OApp receivers verifying a signature not the endpoint. (Live exemplar validating the class: Giddy, $1.3M, Apr 2026, EIP-712 domain-separator replay.)

---

## Cluster 6 — Live-state (shape 6) — concrete confirmed instances
| instance | address | chain | condition |
|---|---|---|---|
| Planet **gFRAX** market | `0xc73009ceecf7a11da93d1472211486bb883beb40` (pool `0x0`) | BSC | TWAP price source configured against **pool = address(0)** — verify listing + whether `getUnderlyingPrice` returns 0 / reverts |
| Planet **gBNBx** market | `0xe39fa6154cce2f859bc6976cd19a0d49f4962428` (pool `0x0`) | BSC | same |
| Planet oracle (registry) | `0xe235ee21299b232b13e9a119e553cc5d8a56cd0c` | BSC | settings contract funded markets resolve through |

**Method for a wider sweep** (one storage read / `eth_call` each): EIP-1967 impl slot `0x360894…382bbc` set while the initializer-guard slot is still `0`; oracle pool → `address(0)` via a UniV3 fee tier ∉ {100,500,3000,10000}; admin/owner `== address(0)` where a check needs non-zero; a governance-timelock `QueueTransaction` holding a proxy upgrade / role reassignment over a contract with live approvals.

---

### Address-quality caveats
- BNB creation dates are unpinned (no free API) — everything else on BSC (code, source, config, pools, owners) is read live.
- Approval counts are ~1-year **lower bounds** (Etherscan `getLogs` 1000-result cap).
- "Verified/patched" was checked where claimed (Furucombo impl; Level impl flagged to verify) — a resolved address is not a safety judgement, only a correct pointer for the next stage.
