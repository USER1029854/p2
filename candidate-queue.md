# Protocol-Tier Candidate Queue — BNB / Ethereum / Arbitrum / Base

**Stage:** candidate surfacing (Stage 1). **Date:** 2026-08-20.
**What this is:** a queue of contracts that earn a deep read, each tagged with the exact shape that flagged it and grouped into the system/family it belongs to. **What this is not:** findings. Nothing here is audited, simulated, proven reachable, or exploited. Reachability, dependency resolution, and exploitability are the next stage's job. Everything referenced is public on-chain data and public post-mortems.

**Target severity:** fund loss / authority takeover (HIGH/CRITICAL). Griefing, DoS, and low-severity shapes are out of scope.

---

## How to read this

Two confidence tiers, because the honest thing to hand the next stage is both what I proved and what I only located:

- **`CONFIRMED-LIVE`** — the address, its authority, and the relevant live state were verified on-chain during this session. The verification method is stated inline. These are precision entries.
- **`FLAGGED`** — located from the modeled exploit distribution and/or the DefiLlama index; the protocol/token is real but the **money/authority contract or the shape has not been confirmed on-chain** (usually because it needs source-depth, a paid API, or a chain my free tooling can't log-scan). The gap is named per entry. A flagged candidate handed over with its gap beats a silent omission.

Ranking is by **authority**, not balance or TVL. A zero-balance contract with live standing approvals or a live mint/registry role outranks a fat clean template.

### Shape catalog reference (used as tags below)

1. Signature / proof verification 2. Caller-supplied identity/context 3. Thin-source pricing 4. Diverged vault/market accounting 5. Free-to-manufacture eligibility 6. Live-state conditions 7. Arbitrary external call + standing authority. (`B` = bridge trust sub-shape.)

---

## Method & the two inversions, applied

- **Rank by authority, not balance.** The strongest cluster below (Cluster 1) is a set of **zero-balance** contracts that are top candidates precisely because thousands of funded wallets point standing ERC-20 approvals at them. I measured that authority directly: `eth_getLogs` for `Approval(owner,spender,value)` with `topic2 = contract`, all-token, on Ethereum via Etherscan V2.
- **Unwatched, not unaudited.** Watched (high TVL, active bounty, named security team, recent fame) → *deprioritized*, because many eyes already looked. So the famous fresh-and-huge index rows (Chainlink CCIP, Circle Gateway, Robinhood Chain Bridge, Grove/Sky, Hyperlane, Cooler) are **deliberately excluded** as watched infra, and the queue leans into obscure forks, sunset deployments, and small fresh protocols instead.
- **Resolve to the money/authority contract, one hop.** The DefiLlama-named address is bookkeeping in every case I checked — `Avalon → AVL token`, `ADI Bridge → ADI token`, `Alvara → ALVA token`, `Compound → COMP token`. I resolve past the token to the mover where I can, and hand over siblings where I can't.
- **Age the implementation, not the shell.** For proxies I aged the implementation separately from the proxy.
- **Fingerprint the flaw, not the instance.** Fork families are clustered so one broken money-path implies every clone.

---

## Tooling & coverage matrix (be honest first)

| Chain | State reads (balance/storage/code/call) | Event logs (approvals) | Verified source | Creation date/block |
|---|---|---|---|---|
| Ethereum (1) | ✅ Etherscan V2 + publicnode RPC | ✅ Etherscan V2 `getLogs` | ✅ Etherscan V2 / Sourcify | ✅ |
| Arbitrum (42161) | ✅ Etherscan V2 + publicnode RPC | ✅ Etherscan V2 `getLogs` | ✅ Etherscan V2 / Sourcify | ✅ |
| Base (8453) | ✅ Blockscout + publicnode RPC | ⚠️ Blockscout only (flaky) | ✅ Blockscout / Sourcify | ✅ Blockscout |
| **BNB (56)** | ✅ **public RPC only** (dataseed/publicnode) | ❌ **`getLogs` capped ("limit exceeded")** | ⚠️ Sourcify (partial) / bscscan web | ❌ **no free creation-date API** |

**The provided keys are Ethereum-only in practice:** the Etherscan V2 key returns *"Free API access is not supported for this chain"* for BNB (56) and Base (8453); it works for ETH (1) and ARB (42161). Blockscout has no BNB instance. So **BNB Chain is the hard gap** — I can read state and (partial) source there, but cannot log-scan approvals or pin creation dates from the creation tx. BNB entries below are confirmed on *state* but carry an explicit age/authority-scan gap.

**Structural blind spots** (expanded at the end): the new-deployment firehose (esp. BNB & Base), the DefiLlama paid `/forks` and `/oracles` endpoints (fork lineage had to be reconstructed from category + naming + prior knowledge), and per-chain log/creation gaps above.

---

# Cluster 1 — Standing-approval sinks & arbitrary-call routers
### shape 7 (arbitrary external call + standing authority) + deprecated/ancient hump

The spine of the "rank by authority, not balance" inversion. Every contract here holds **~0 native balance** yet is the live target of large, un-revoked ERC-20 approvals from funded wallets. Approval counts are a **~1-year lower bound** (Etherscan `getLogs` caps at 1000 results/query; "1000" means *saturated*, i.e. far more). The next stage's job is to confirm which specific approvals still have non-zero `allowance()` and whether the contract's privileged/arbitrary-call path can still pull them.

**Shared trait / lineage:** these are bridge/DEX aggregator "diamond or router" designs whose whole purpose is to `transferFrom` a user and then perform an outbound call — the exact (approval × arbitrary-call) product the shape describes. Two of them (LI.FI, Multichain) are re-exploitation or dead-authority cases.

### 1.1 `CONFIRMED-LIVE` — 0x ERC20Proxy (ancient allowance target) — shape 7, ancient hump
- **Chain / address:** Ethereum · `0x95E6F48254609A6ee006F7D493c8e5fB97094ceF`
- **Created:** 2019-07-13 (verified via Etherscan `getcontractcreation`). ~6-year-old allowance target — the ancient hump.
- **Authority (how confirmed):** `getLogs` Approval→spender over ~1 yr = **1000 events (saturated) across 11 tokens, dominated by WETH (844) and USDT (132)**. Zero native balance. This is the ERC20 allowance target for 0x v2/v3; users approved it once and never revoked.
- **Money logic:** classic AssetProxy — pulls approved ERC-20s on behalf of the 0x Exchange when an order settles.
- **Shape(s):** 7 (standing authority behind a settlement mover); ancient-hump deprecated (superseded by 0x v4's allowance target, but never de-authorized by old users).
- **Role + siblings:** allowance target; sibling = 0x Exchange contracts and v4 `ZeroEx` (`0xDef1C0…`, the watched current system).
- **Codebase / fork:** 0x Protocol (canonical, not a fork).
- **Prior review signal:** 0x is heavily audited/**watched** — caveat: the *live approval residue on the deprecated proxy* is the unwatched surface, not the code.
- **Disclosure path:** 0x has an Immunefi program (verify current scope). A pull-path finding here is reportable.

### 1.2 `CONFIRMED-LIVE` — LiFiDiamond — shape 7, re-exploitation history
- **Chain / address:** Ethereum · `0x1231DEB6f5749EF6cE6943a275A1D3E7486F4EaE` (same address multichain: ARB/Base/BSC/others)
- **Created:** 2022-10-20, block 15788692 (verified).
- **Authority:** `getLogs` = **1000 (saturated) / 151 distinct tokens** in ~1 yr, top WETH (386) + USDT (163). ~0 balance.
- **Money logic:** EIP-2535 diamond; facets pull a user's approved token and route it through an arbitrary external call (swap/bridge). The authority is the aggregate approval; the vector is any facet that forwards caller-controlled calldata/target.
- **Shape(s):** 7; **re-exploitation** signal — LI.FI was drained in **2022 and again in 2024**, both via a facet making arbitrary calls against user approvals. New facets are added continually (unwatched deltas).
- **Role + siblings:** the router itself; siblings = its facet implementations and `DiamondCutFacet`/`PeripheryRegistry`. Fingerprint the **facet set**, not the diamond shell.
- **Codebase / fork:** LI.FI (canonical). Its pattern is widely forked by obscure aggregators — see 1.6.
- **Prior review signal:** **watched** (active Immunefi, post-incident scrutiny) → deprioritize the core; prioritize *newly added facets* and forks.
- **Disclosure path:** LI.FI Immunefi (active).

### 1.3 `CONFIRMED-LIVE` — Socket Gateway — shape 7
- **Chain / address:** Ethereum · `0x3a23F943181408EAC424116Af7b7790c94Cb97a5`
- **Created:** 2023-03-17, block 16848303 (verified).
- **Authority:** `getLogs` = **1000 (saturated) / 187 distinct tokens** in ~1 yr, top WETH (315) + USDT (92). Dust balance (~0).
- **Money logic:** Bungee/Socket gateway — pulls approved tokens and dispatches to route implementations that perform outbound calls.
- **Shape(s):** 7; **prior incident** — drained Jan 2024 (~$3.3M) via an *unverified route* that performed arbitrary calls on approvals. Route registry is the recurring surface.
- **Role + siblings:** gateway; siblings = registered route implementations (each is an arbitrary-call surface).
- **Codebase / fork:** Socket (canonical).
- **Prior review signal:** watched (Immunefi, post-incident). Same posture as LI.FI — chase new routes.
- **Disclosure path:** Socket Immunefi (verify current scope).

### 1.4 `CONFIRMED-LIVE` — Multichain Anyswap Router V4 & V7 — shape 7 / B, dead authority
- **Chain / addresses:** Ethereum · **V4** `0x6b7a87899490EcE95443e979cA9485CBE7E71522` (created 2021-06-18, block 12657964) · **V7** `0x765277EebeCA2e31912C9946eAe1021199B39C61` (created 2021-04-15). Also deployed on BSC/ARB/Base.
- **Authority (how confirmed):** V4 = **478 approvals / 8 tokens** and V7 = **131 approvals / 52 tokens** in ~1 yr — i.e. wallets are *still approving a dead bridge*. Top tokens USDC/USDT/DAI/WBTC/WETH/MIM. Zero balance.
- **Money logic:** `anySwapOut*` pulls approved tokens; cross-chain release was gated by an off-chain MPC federation.
- **Shape(s):** 7 + B (bridge trust). This is the canonical **"empty contract that still holds standing authority is not excluded"** case: Multichain collapsed in **July 2023** (funds drained, team/MPC keys compromised, founder detained). The routers are defunct but the **approval surface is live and growing**, and the privileged path is controlled by compromised keys.
- **Role + siblings:** routers; siblings = per-chain `AnyswapV*ERC20` wrapped-asset contracts (mint authority held by the same dead MPC).
- **Codebase / fork:** Anyswap/Multichain. Widely forked by smaller bridges that copied the MPC-router pattern.
- **Prior review signal:** dead project, **no team, no bounty, no disclosure channel.** This changes the next stage's action: a confirmed live-pull here has **no one to responsibly report to** → route to *public user-revocation warning / direct outreach*, not a bounty. That is the honest monetization path for this one.

### 1.5 `CONFIRMED-LIVE (residual)` — Furucombo proxy — shape 7, vector patched, approvals live
- **Chain / address:** Ethereum · `0x17e8Ca1b4798B97602895f63206afCd1Fc90Ca5f` (proxy created 2021-01-09, block 11618386)
- **Authority / state (how confirmed):** 59 approvals / 41 tokens in ~1 yr; ~0 balance. **EIP-1967 impl = `0x86765dde9304bea32f65330d266155c4fa0c4f04`, created 2021-02-26** (block 11933243) — i.e. the *post-hack fixed* handler (Furucombo was drained Feb 2021 via an attacker-registered "evil cube"/implementation).
- **Why still listed (honestly):** the classic arbitrary-call vector is patched, so this is a **weaker** candidate than 1.1–1.4. Residual surface = the handler/cube registry (any newly registerable handler that forwards calldata re-opens the (approval × arbitrary-call) product). Handed over so the next stage can check the current registry, not the old vector.
- **Codebase / fork:** Furucombo (canonical). **Disclosure:** Furucombo had an Immunefi program (verify).

> **Next-stage note for Cluster 1:** the multichain aggregators (LI.FI, Socket) carry the *same* diamond/gateway address on Arbitrum, Base, and BSC. I confirmed the Ethereum approval surface; the per-chain surfaces are almost certainly larger and were **not** log-scanned (Base flaky, BSC capped). Treat each chain's facet/route set as a separate fingerprint.

---

# Cluster 2 — Compound/Venus-fork lending oracles
### shape 3 (thin-source pricing) + shape 6 (live-state) + re-exploitation — BNB Chain

The "obscure fork of a watched protocol" inversion in its purest form: Venus and Compound are watched; their **BSC forks** copied the money-market code and wired it to a **spot-manipulable price source**, and got a fraction of the scrutiny. The bug lives in the price path they changed.

### 2.1 `CONFIRMED-LIVE` — Planet Finance oracle (UniswapAnchoredView) — shape 3 + re-exploitation
- **Chain / address:** BNB Chain · `0xe235ee21299b232b13e9a119e553cc5d8a56cd0c`
- **Created:** ⚠️ gap — no free BNB creation-date API; contract predates the Mar-2026 incident. Age unpinned (next stage: bscscan web / archival).
- **Authority / state (how confirmed):** **live** — codesize 12,938; verified source on Sourcify is a `UniswapAnchoredView` (files `UniswapAnchoredView.sol`, `UniswapConfig.sol`, `UniswapLib.sol`); owner `0xfd525f21c17f2469b730a118e0568b4b459d61b9`. `UniswapLib.sol` **contains both `getReserves()` and `currentCumulativePrices()`** — confirmed on-chain.
- **Money logic:** the price oracle a Compound-fork comptroller consults to value collateral and size borrows. It reads **live PancakeSwap-V2 reserves** into a counterfactual cumulative-price for the current block's time-slice.
- **Shape(s):** **3** (valuation derived from spot AMM reserves an attacker moves in the same tx) + **6** (live-state: it's the settings contract funded markets resolve through — "holds nothing, controls everything") + **re-exploitation**: a March 2026 attack executed this exact manipulation and only **failed on an out-of-gas fluke at the 11th borrow cycle** — no fix is documented, so the path is presumed **unpatched**.
- **Role + siblings (hand over all — I resolved the oracle, not the full market set):** oracle → the **Comptroller/GammaTroller** (writeup prefix `0x1e0c9d09…`), the `gToken` markets (`gUSDT` proxy `0x045e2df6…`→impl `0x2f64203e…`; `gAQUA` proxy `0xcd221e15…`→impl `0x62535b49…`), the **AQUA token** (`0xb3cb6d2f…`) and the **AQUA/WBNB PancakeSwap-V2 pair** (`0x7cde1a8e…`). Prefixes are from the DarkNavy post-mortem; **full addresses need resolution** (my BNB tooling can't name-search). The mover is the gToken market that borrows on the oracle's word.
- **Codebase / fork:** Compound V2 `UniswapAnchoredView` lineage, forked to read PancakeSwap. Every gToken market shares the flaw.
- **Prior review signal:** one documented (failed) attack; patch status unknown; small/obscure BSC protocol.
- **Disclosure path:** likely abandoned/no formal bounty (verify). If confirmed, direct outreach + public warning.

### 2.2 `FLAGGED` — Compound/Venus BSC-fork family (siblings of the same shape)
- **Shape:** 3 + 6, same as 2.1. **The fork family is the candidate**, not one address.
- **Why:** the modeled distribution shows this exact pattern recurring on BSC (Planet's failed attack Mar 2026; Venus's own THENA supply-cap/oracle incident Mar 2026 — Venus itself is watched, skip the core, chase caps/isolated pools and forks). Named fork targets whose comptroller+oracle should be resolved and their oracle checked for the **shape-6 sub-case** (a configured Uniswap/Pancake pool that resolves to `address(0)` — e.g. a fee tier ∉ {100,500,3000,10000} → `factory.getPool()==0` → prices at zero): **Fortress Loans, Annex Finance, ForTube, Channels Finance, Ola Finance-style isolated pools**, and any small "lend/earn" BSC protocol running a `UniswapAnchoredView` or a hand-rolled `getReserves()`/`balanceOf(pair)` price.
- **Gap named:** addresses not resolved (BNB name-search unavailable); shape is confirmed *as a family pattern*, not per-instance. High next-stage value because resolution is cheap for them (they read state cheaply).

> **Also confirmed-but-dropped (why on-chain checks matter):** Sonne Finance's cited **Base** soToken markets (`soWETH 0xf7B5965f…`, `soUSDC.e 0xEC8FEa79…`, `soUSDCnative 0x1AfD1fF9…`) **revert on `getCash()`/`totalSupply()`/`comptroller()`** and one has **codesize 0** — decommissioned/wrong-chain corpses, **excluded**. Sonne remains a live **shape-4 exemplar** (its May-2024 $20M exploit was empty-market first-deposit/donation rounding on a Compound fork) — use the *pattern* to screen live Compound forks for a market whose supply has returned to zero on old code.

---

# Cluster 3 — GMX-style perp forks & referral engines
### shape 3 (spot mark price) + shape 5 (free-to-manufacture) + deprecated-but-funded

### 3.1 `CONFIRMED-LIVE` — GMX V1 Vault (sunset, still funded) — deprecated hump anchor
- **Chain / address:** Arbitrum · `0x489ee077994B6658eAfA855C308275EAd8097C4A`
- **Created:** 2021-08-31, block 227091 (verified).
- **Authority / state (how confirmed):** GMX V1 was **sunset July 2025** (GLP no longer active) yet the Vault **still holds ~$1M+**: WBTC 5.91, LINK 11,257, FRAX 383,819, WETH 6.58, USDC.e ~263k, USDC ~21.7k, DAI 5,183, UNI 1,886, USDT 2,684 (all read via `balanceOf(vault)` on Arbitrum). Deprecation + non-zero exposure is itself the candidate.
- **Money logic:** GLP shared-liquidity vault; positions priced via `VaultPriceFeed`.
- **Shape(s):** deprecated-but-funded; watch for **3** in the price-feed wiring of the *sunset* config (less-watched than V2).
- **Prior review signal:** **watched** (GMX has a large Immunefi bounty) → the V1 *core* is deprioritized; the value is that sunset state is re-checked by fewer eyes. **Primary use of this entry:** the reference implementation whose **forks** (below) are the real targets.
- **Disclosure path:** GMX Immunefi (active).

### 3.2 `CONFIRMED-LIVE` — Level Finance `LevelReferralControllerV2` — shape 5, deprecated
- **Chain / address:** BNB Chain · `0x977087422C008233615b572fBC3F209Ed300063a`
- **State (how confirmed):** **live transparent proxy** — codesize 2,104; **EIP-1967 impl `0x0e6d6c8d7604a7ef4948bbf421c4a031d9eeddb2`** (codesize 10,006); ProxyAdmin `0x8f886b4b10344289cead777953f95fa0317bcd33`; owner `0x6023c6afa26a68e05672f111fdbb1de93cbac621`. Creation date = BNB gap.
- **Money logic:** referral reward accounting/claim for a GMX-style perp DEX (LVL rewards per epoch).
- **Shape(s):** **5** (free-to-manufacture) — `claimMultiple` had **no check that an epoch isn't re-claimed** (no per-epoch dedup ledger), drained ~$1M (214k LVL) in **May 2023**. The bug was introduced in a **post-audit upgrade** (Quantstamp audited an earlier impl) — a textbook silent-divergence + "audit says nothing about current deployed state."
- **Role + siblings:** referral controller; siblings = Level's `LevelPool`/`LiquidityRouter` perp core (GMX-lineage → shape 3 candidates) and the LVL/LGO tokens.
- **Codebase / fork:** Level Finance (GMX-family perp on BSC). Level wound down after 2023 → **deprecated**; verify current impl is the patched one and whether epochs are still funded.
- **Disclosure path:** post-wind-down, likely no active bounty (verify).

### 3.3 `FLAGGED` — GMX V1 perp-fork family — shape 3 (spot/oracle mark price)
- **Shape:** 3 (and 4 in GLP accounting). **Family candidate.** GMX V1's `Vault` + `VaultPriceFeed` pattern was forked widely; forks that weakened the Chainlink+spread price feed toward AMM spot are the money path. Named targets to resolve their `Vault`/`PriceFeed` and confirm the price source: **Vaultka** (Arbitrum, surfaced in search), **Mummy Finance**, **Morphex**, **Metavault.trade**, **OPX/OPX Finance**, **El Dorado Exchange**. Several are on Arbitrum/BSC/Base and are semi-abandoned (fresh-bug-at-deploy or deprecated-but-funded).
- **Gap named:** exact `Vault` addresses not resolved this session; hand the family to the next stage with "resolve `Vault` + `VaultPriceFeed`, check the price source."

---

# Cluster 4 — Fresh-hump, unaudited, obscure protocols (index-derived)
### mixed shapes — located from the DefiLlama free index; money-contract gap named per entry

These are **FLAGGED**: real, funded, fresh (listed 2026), **unaudited or low-audit**, and *not* watched infra. The DefiLlama `address` resolves to the **token** in every case (confirmed on-chain), so the money/authority contract is the named gap. The value: these are exactly the "read the code at deploy time" fresh-hump population my log-scanning can't otherwise reach.

| Protocol | Chain(s) | Listed | TVL | Audit | Index addr (token — bookkeeping) | Shape to check | Next-stage resolution |
|---|---|---|---|---|---|---|---|
| **AZverse Perps** | ARB/BNB/ETH/Bitcoin | 2026-07 | ~$51.7M | none | — | 3/4 (perp mark price, share acct) | resolve "Arbitrum Asset Vault"; note **partly custodial** (qualified-custodian + BTC hot wallet) — trust shape B on the custodial half |
| **3F** | Ethereum | 2026-05 | ~$29M | none | — (token unlisted) | 3/4 (RWA lending valuation) | resolve lending pool + NAV source |
| **Avalon Superearn** | Ethereum | 2026-02 | ~$30.8M | none | `AVL 0x5c8d0c48…` (EIP-1967 proxy, impl `0x3228995749…`, 2025-01-03) | 4 (4626/share acct) | resolve the earn vault behind AVL; check `totalAssets`/withdraw allowance |
| **ADI Bridge** | Ethereum | 2026-07 (token 2025-11-20) | ~$4.5M | none | `ADI 0x8b1484d5…` (EIP-1967 proxy, impl `0x9cb8142aeb…`) | 2/B (caller-asserted source / mint) | resolve bridge mint/release executor |
| **Alvara** | ETH/Base | 2026-05 (token 2024-02-25) | small | none | `ALVA 0x8e729198…` (proxy, impl `0x5669fa5a70…`) | 4 (basket/index NAV) | resolve BTS factory + a live basket; NAV component pricing |
| **Hibachi Bridge** | Arbitrum | 2026-05 | ~$5.3M | none | — | 2/B | resolve bridge executor |
| **TxFlow Bridge** | Arbitrum | 2026-04 | ~$15.1M | audited(2) | — | 2/B | resolve executor; audited ≠ current state |
| **SODAX / SoDEX Bridge** | ARB/BNB/ETH/Base | 2026-08 | ~$2–61M | mixed | `SOSO 0x624e2e7f…` (Base, token) | 1/2/B | resolve settlement/mint contract |

**Excluded from this table as watched infra** (fresh + big but many eyes): Chainlink CCIP ($1.8B), Circle Gateway ($63M), Robinhood Chain Bridge ($381M), Grove Finance ($2.4B, Sky ecosystem), Hyperlane ($85M), Cooler Loans ($217M, Olympus). Deprioritized per the inversion, not because they're safe.

---

# Cluster 5 — Signature / proof verification (the largest class)
### shape 1 — represented at family level + method (no clean single instance resolved this session)

The distribution's largest single class, and the one no bare detector catches. I did **not** resolve a confirmed on-chain instance on the four chains this session (it needs source-depth I prioritized elsewhere), so this is handed over as a **method + target list**, honestly labeled.

- **Live exemplar validating the weight:** **Giddy** ($1.3M, April 2026) — EIP-712 domain separator missing chainId/contract binding → signatures replayable across contexts. (Polygon, off my four chains, but the shape is chain-agnostic.)
- **On-chain-readable sub-shapes to grep in source** (next stage): an EIP-712 struct hash covering **fewer fields** than the struct it names; `SignatureChecker`/`isValidSignature` called against a signer that arrives as a **caller-supplied parameter**; an `ecrecover` result **never compared to `address(0)`**; `keccak256(abi.encodePacked(...))` over **two+ consecutive dynamic-bytes** fields (SWC-133 collision); a discarded `staticcall` success flag; an entrypoint literally shaped like a bypass (`prooflessDeposit`, `claimWithSig`).
- **Where they live (target families on ETH/ARB/Base/BNB):** obscure **intent/RFQ settlers and "gasless"/meta-tx claim relayers** (forks of CoW/UniswapX/1inch-Fusion — chase the forks, the originals are watched); **airdrop/points claim distributors** (also shape 5); **permit-based zap routers**; **LayerZero OApp receivers** that verify a signature instead of the endpoint. These are the highest-yield source-read targets in the whole queue.

---

# Cluster 6 — Live-state conditions (shape 6)
### one confirmed instance + a method the source-only reader is blind to

- **Confirmed instance:** the **Planet Finance oracle (2.1)** is also a live-state candidate — it's the registry/settings contract funded markets resolve through, live on-chain now.
- **Method handed over (one `eth_call` / one storage read each):**
  - **Uninitialized proxy / diamond facet:** EIP-1967 impl slot `0x360894…382bbc` set while the initializer-guard slot is still `0` → a callable `initialize*` on a live proxy. (I built and validated the storage-read path; scanning a candidate set for this is the next cheap sweep.)
  - **Oracle pool → `address(0)`:** a configured Uniswap/Pancake V3 fee tier ∉ {100,500,3000,10000} so `factory.getPool()` returns `0` and the oracle prices reserves at zero. Directly checkable on any Compound-fork oracle resolved in Cluster 2.
  - **Admin/owner at `address(0)`** where a check needs it non-zero; **governance timelock queue** holding a queued proxy-upgrade / role-reassignment on a contract with live approvals (lead-time candidate; readable from the Timelock's `QueueTransaction` events on ETH/ARB).

---

# What this pass structurally could not reach

Stated plainly so the gaps are visible, not silent:

1. **BNB Chain is half-blind.** Free Etherscan V2 excludes chain 56; there is no Blockscout BNB instance; public dataseed `eth_getLogs` is capped ("limit exceeded"). I can read BNB **state and partial source** but **cannot log-scan approvals or pin creation dates**. Every BNB entry carries that gap. This under-samples the single most fork-heavy, fresh-deploy-heavy chain in the target set.
2. **The new-deployment firehose.** Fresh-hump bugs are exploited within days of deploy; a periodic index re-scan (what I did) structurally misses contracts deployed-and-drained between snapshots. I have no live mempool/new-contract stream — especially costly on BNB and Base.
3. **Paid data was paywalled.** DefiLlama `/forks` and `/oracles` (the direct fork-lineage and oracle-consumer maps the task points at) require the paid plan / the OAuth-gated MCP, which cannot be completed headless without the user's DefiLlama subscription. Fork lineage here was reconstructed from category + naming + prior incident knowledge — good, but not the authoritative fork map.
4. **Approval scans are a lower bound.** Etherscan `getLogs` caps at 1000 results; "1000" entries above mean *saturated*, and I scanned ~1 year, not full history — so aggregate standing authority is **understated**, never overstated.
5. **Signature (shape 1) and diverged-4626 (shape 4) need source-depth** I spent on breadth elsewhere; both are handed over as method + target families rather than confirmed instances.
6. **Directory listing thresholds hide the smallest protocols** — the sub-$100k obscure forks that are prime unwatched candidates are exactly the ones below DefiLlama's listing bar.

---

## Appendix — reproducibility

- On-chain toolkit: `scratchpad/tk.py` (Etherscan V2 unified API for ETH/ARB state+logs+source+creation; publicnode/dataseed RPC for all four chains' state; Blockscout for Base; Sourcify for cross-chain verified source). Approval authority = `eth_getLogs` topic0=`Approval`, topic2=`spender`, all-token.
- Confidence is per-entry (`CONFIRMED-LIVE` vs `FLAGGED`), with the on-chain method or the named gap inline.
- Verified-source ≠ reviewed; a past audit ≠ current deployed state; a known team / powerful admin ≠ disqualifier. None of these were treated as safety.
