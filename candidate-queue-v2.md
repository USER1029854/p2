# Candidate Queue v2 — authority-first, "unwatched" made measurable

**Rerun with a better method.** v1 started from a directory (DefiLlama) and filtered down. v2 inverts that: it **discovers candidates from the approval graph itself** — the contracts that funded wallets actually point standing authority at — then subtracts the watched set. No directory decides what's interesting; on-chain authority does. And "unwatched" is treated as a **measurable signal**, not proxied by "unaudited."

**Date:** 2026-08-20 · **Chains:** Ethereum, Arbitrum, Base (log-scanned) + BNB (state/source only). **Candidates, not findings** — the next stage proves reachability.

---

## The method (why this is wide *and* precise)

**Operationalizing "unwatched" = live authority × collapsed attention × unreadability.**

1. **Discover by authority, directory-free.** For each chain, pull recent `Approval(owner,spender,value)` logs on the blue-chip tokens (USDC/USDT/DAI/WETH/WBTC/cbBTC), aggregate by **spender**, and rank by **distinct funded approvers**. That surfaces every contract users are extending standing `transferFrom` authority to — the exact "rank by authority, not balance" axis. Result: **1,233 non-famous spenders on Ethereum, 451 on Arbitrum, 227 on Base.**
2. **Subtract the watched.** Remove a denylist of famous routers/aggregators/protocols (Permit2, Uniswap, 1inch, 0x, CoW, Paraswap, Kyber, Odos, Balancer, Aave, Morpho, CCTP, Across, GMX, Camelot, Pancake, …). What remains is the long tail — the **unwatched** authority sinks.
3. **Rank "unwatched" explicitly.** A contract scores higher when it is **unverified** (nobody even made it readable — the strongest unwatched signal), holds authority on **multiple chains**, is in the **fresh** (days–months) or **ancient** (years, untouched) hump, and runs **custom** (non-template) logic.
4. **Confirm on-chain.** Every featured entry below was checked live this session: distinct approvers, code size, balance, verified/unverified, creation date, proxy→impl, owner, and — for lending forks — the oracle/market wiring.

This is directory-free, so it finds contracts **no TVL ranking lists** — and it's precise, because authority is measured, not guessed.

---

## Ranked shortlist — the unwatched-authority board

> "approvers" = distinct funded wallets granting standing ERC-20 allowance, sampled over a recent window (a **lower bound**). ✅ verified source · 🕳 **unverified** (unreadable = unwatched) · 💰 native balance held.

| # | chain | address | approvers | state | what it is | shape | why unwatched |
|---|---|---|---|---|---|---|---|
| 1 | ETH+ARB | `0xc1d13492285eb664951e201bf7c80c7c6318a1b5` | 122 | 🕳 22KB, 💰48 ETH | **unverified** contract, created **2026-06-11** | 7 / 2 | unverified on *both* chains, fresh, holds ETH + broad approvals |
| 2 | ETH | `0x40aa958dd87fc8305b97f2ba922cddca374bcd7f` | 268 | ✅ `TokenApprove` | approve-proxy (OpenOcean/O3-style), **2022-03-18** | 7 | ancient approve-proxy, 268 approvers, unwatched residue |
| 3 | ETH+ARB+Base | `0x8157a9d65807521fbb8db8f37eeecefdd247e9b1` / Base `0x57df6092…` | 170 | 🕳 1610b | **unverified** multichain (same bytecode size on 3 chains) | 7 / 2 | unverified everywhere it's deployed |
| 4 | ARB | `0x0d9d44b6d55f0413c9fd168e78e9e2aab794bfbd` | 124 | ✅ `Vault`, custom | fresh vault, **2026-04-03**, non-standard iface | 4 / 7 | fresh custom vault, top ARB approver-sink |
| 5 | ETH+ARB | `0xbc1d9760bd6ca468ca9fb5ff2cfbeac35d86c973` | 61 | 🕳 22KB | **unverified** multichain, **2025-12-17** | 7 | 22KB of unreadable logic holding approvals on 2 chains |
| 6 | ETH | `0x69460570c93f9de5e2edbc3052bf10125f0ca22d` | 124 | ✅ `RangoDiamond` → `RangoChainFlipFacet` | bridge-aggregator diamond | 7 | Rango = the *obscure* LiFi/Socket sibling; arbitrary-call + approvals |
| 7 | ETH | `0xda5928d59ece82808af2cbbe4f2872fea8e12cd6` (+comptroller) | 57 | ✅ `CErc20Delegator` | **Compound fork "caWBTC"**, 12 markets, **2025-03** | 4 / 6 | unwatched Ethereum Compound fork |
| 8 | ARB | `0x9e36cb86a159d479ced94fa05036f235ac40e1d5` | 14 | ✅ `AstherusVault`, 💰**1345 ETH** | vault proxy, **2025-04-03** | 4 | 1,345 ETH behind one vault, thin approver set = few eyes |
| 9 | ETH | `0xb300000b72deaeb607a12d5f54773d1c19c7028d` | 61 | ✅ `Diamond` → impl 🕳 | vanity-address diamond, **unverified impl** | 7 | diamond whose implementation is unreadable |
| 10 | ARB | `0xff27baee76495a33caed3c7cad31e404034b8911` | 12 | ✅ `AvocadoLending` | Instadapp Avocado smart-wallet lending, **2026-05-01** | 2 / 7 | fresh delegation-authority surface |
| 11 | ETH | `0x1e0049783f008a0085193e00003d00cd54003c71` | 322 | ✅ `Conduit` | settlement conduit, vanity address | 7 / 1 | 322 approvers behind a "conduit" nobody audits publicly |
| 12 | ARB | `0xd46e9950f36ec60e805a5f61e0bd955a90b8f125` | 25 | ✅ `BatchZeroTokenFromTo` | batch `transferFrom` executor | 7 | name *is* the shape: batched pulls on approvals |
| 13 | Base | `0xbeeff2490feffa212fac2f6553682c219e6a8845` | 22 | ✅ `VaultV2` | Base vault ("beeff…" vanity ⇒ Beefy-family — verify) | 4 | per-vault scrutiny ≪ protocol scrutiny |
| 14 | ARB | `0x7452c558d45f8afc8c83dae62c3f8a5be19c71f6` | 53 | ✅ `Router` | generic router, **2023-07-04** | 7 | unnamed "Router" with real approver base |
| 15 | Base | `0xe1f8cd9ac4e4a65f54f38a5cdafca44f6dd68b53` | 51 | 🕳 24.5KB | **unverified** Base-native, large | 7 | 24KB unreadable, 51 approvers, Base-native |

Plus the BNB cluster resolved in the previous pass (Planet Finance oracle + 16 markets; Level referral controller) — carried forward in Cluster C / the `candidate-addresses.md` dossier.

---

## Cluster A — Unverified-but-authoritative (the purest "unwatched")

The task's own rule: *"if it is genuinely unreadable and holds money or authority, keep it and flag it — that earns the deep pass on that basis alone."* These are contracts **nobody bothered to verify** yet funded wallets trust with standing `transferFrom`. Unreadability *is* the unwatched signal.

| chain | address | approvers | code | balance | created | cross-chain |
|---|---|---|---|---|---|---|
| ETH+ARB | `0xc1d13492285eb664951e201bf7c80c7c6318a1b5` | 122 | 4,635 | **48 ETH** | 2026-06-11 | unverified on ETH & ARB |
| ETH+ARB | `0xbc1d9760bd6ca468ca9fb5ff2cfbeac35d86c973` | 61 | 22,123 | 0 | 2025-12-17 | unverified on both |
| ETH+ARB+Base | `0x8157a9d65807521fbb8db8f37eeecefdd247e9b1` (+ Base `0x57df6092…`, same 1,610 size) | 170 | 1,610 | 0 | 2025-07-14 | unverified on all three |
| Base | `0xe1f8cd9ac4e4a65f54f38a5cdafca44f6dd68b53` | 51 | 24,542 | 0 | — | Base-native, unverified |
| Base | `0xbf849d99e3182cb9c8654c797d404c339d93b146` · `0x698cb2b6dd822994581fea6ea4fc755d1363a92f` · `0xcaf22ce31298cf2bf1d152862f80216478ad7c67` | 21 / 18 / 13 | 21.4KB / 9.9KB / 23.8KB | 0 | — | Base-native, unverified |

**Next stage:** decompile / match bytecode against known templates; if any is byte-identical to a verified contract elsewhere, that unlocks the source (I confirmed the approach with `0x4cd00e38`, unverified on ETH but verified as **`RelayDepository`** on Arbitrum). Until then: high authority + zero readability = deep-pass warranted.

---

## Cluster B — Bridge/aggregator routers & approve-proxies (shape 7)

Same (approval × arbitrary-call) product as v1's LiFi/Socket, but the **obscure** members — the inversion says chase these, not the watched leaders.

- **RangoDiamond** ETH `0x69460570c93f9de5e2edbc3052bf10125f0ca22d` (impl facet `0xad3bc44db7208a14905b10ba61a5b3971e5be5ae` = `RangoChainFlipFacet`) — bridge aggregator; the less-watched LiFi/Socket sibling; multichain.
- **Diamond** ETH `0xb300000b72deaeb607a12d5f54773d1c19c7028d` (impl `0x7ec117ed…` **unverified**) — vanity-address diamond, 61 approvers, unreadable implementation.
- **TokenApprove** ETH `0x40aa958dd87fc8305b97f2ba922cddca374bcd7f` (2022) — ancient approve-proxy pattern (OpenOcean/O3-style), 268 approvers still live.
- **Conduit** ETH `0x1e0049783f008a0085193e00003d00cd54003c71` — 322 approvers behind a settlement "conduit"; also verify shape 1 (does it settle on a signature?).
- **BatchZeroTokenFromTo** ARB `0xd46e9950f36ec60e805a5f61e0bd955a90b8f125` — the name is the mechanism: batched `transferFrom` on approvals.
- **RelayDepository** `0x4cd00e387622c35bddb9b4c962c136462338bc31` (ETH 985 approvers/💰12 ETH — unverified on ETH, verified on ARB/Base) — Relay Protocol bridge deposit; semi-watched, but the ETH deployment ships **unverified**.
- **Bridge2** ARB `0x2df1c51e09aecf9cacb7bc98cb1742757f163df7` · **Router** ARB `0x7452c558…` · **Router** Base `0xcf77a3ba9a5ca399b7c97c74d54e5b1beb874e43`.

*Dropped as watched after identification:* CCTP `TokenMessengerV2` (`0x28b5a0e9…`→`0x555e2725…`), Pimlico `SingletonPaymasterV7` (`0x7777…834c`), 0x `AllowanceHolder`, Uniswap `NonfungiblePositionManager`, `CurveStableSwapNG`, `FluidDexT1`. (Good hygiene proof: the sweep surfaces the famous ones too; the denylist + identification removes them.)

---

## Cluster C — Compound-fork lending (shape 3 / 4 / 6)

- **caWBTC / unnamed Ethereum Compound fork** — market `0xda5928d59ece82808af2cbbe4f2872fea8e12cd6` (`CErc20Delegator`), **Unitroller** `0x0b9af1fd73885ad52680a1aeaa7a3f17ac702afa`, oracle `0xfba2712d3bbcf32c6e0178a21955b61fe1ff424a` (`ChainlinkPriceOracle`), **12 markets**, created **2025-03-19**. Oracle is Chainlink-based (so *not* the spot-manipulation shape 3) → screen for **shape 4** (empty-market/first-depositor rounding on the fork) and **shape 6** (any market with a mis-set/zero feed). Oracle owner `0x6c15e4bc44cc5674b1d7956d0e9596d2e509ed24` can set feeds.
- **Planet Finance (BNB)** — full market set already resolved in `candidate-addresses.md`: oracle `0xe235…cd0c` (reads live PancakeSwap reserves, shape 3), the 4 **TWAP-priced** markets (gAQUA `0x2f5d7a9d…`, gGAMMA ×2, gFRAX, gBNBx), the **AQUA/WBNB pool** `0x03028d2f8b…`, and the two markets with **pool = `address(0)`** (shape 6). Mar-2026 attack failed only on gas → presumed unpatched.

---

## Cluster D — Vaults & delegation authority (shape 4 / 2)

- **ARB "Vault"** `0x0d9d44b6d55f0413c9fd168e78e9e2aab794bfbd` — fresh (2026-04-03), custom (non-standard getters), **124 approvers** (top ARB sink). Owner `0x84d28ffb4bdccfe39038cb2370c91aed64f409ae`.
- **AstherusVault** ARB `0x9e36cb86a159d479ced94fa05036f235ac40e1d5` (impl `0x896a363007ba67f677eb2d1e8cc00f8b61697d1a`) — holds **1,345 ETH**; Aster/Astherus ecosystem; 2025-04-03.
- **AvocadoLending** ARB `0xff27baee76495a33caed3c7cad31e404034b8911` — Instadapp Avocado smart-wallet lending (2026-05-01); the task's "Safe-module / delegated-spend" family — verify module/delegation authority.
- **VaultV2** Base `0xbeeff2490feffa212fac2f6553682c219e6a8845` — "beeff…" vanity ⇒ Beefy-family 4626 vault; per-vault scrutiny ≪ protocol scrutiny.

---

## Cluster E — Referral / claim (shape 5)
- **Level Finance `LevelReferralControllerV2`** BNB `0x977087422C008233615b572fBC3F209Ed300063a` (impl `0x0e6d…ddb2`) — `claimMultiple` epoch-reuse, drained 2023, wound down; carried from v1.

---

## What this pass could not reach (honest)

- **BNB has no free log index** (`eth_getLogs` capped) — so the authority-first sweep **could not run on BNB**. BNB candidates come from known incidents/forks (Planet, Level), not from the approval graph. This is the biggest asymmetry in the sweep and it under-samples the most fork-heavy chain.
- **Base name-resolution is partial** — Blockscout rate-limits; several high-approver Base contracts remain unverified/unnamed (listed in Cluster A with size + approver counts so the next stage can still act).
- **Unverified contracts (Cluster A) can't be read here** — I measured their authority, not their logic. That's the point (unwatched), but it caps what I can assert about *which* shape applies.
- **Approver counts are lower bounds** — sampled recent windows, capped result sets.
- **The sweep only indexed blue-chip tokens** — approvals in long-tail tokens (the ones most likely mispriced) aren't in these counts; a wider token set would surface more.
- **DefiLlama MCP still unauthenticated** — the paid `/forks` + `/oracles` lineage maps remain out of reach headless; fork clustering here is bytecode/name-based.

---

## Reproducibility
- `sweep.py` — the approval-graph discovery (log-source abstraction: Etherscan V2 for ETH/ARB, Blockscout for Base; aggregate by spender; resolve+classify).
- `watched_spenders.txt` — the denylist of famous/watched spenders (extend per chain).
- `tk.py` / `keccak.py` — on-chain toolkit (state, source, creation, selectors, storage slots).
- `sinks_arb.json`, `base_logs.json` — raw sweep output for audit.

Method is directory-independent and re-runnable per chain: **rank spenders by standing-approval inflow, subtract the watched, keep the long tail, confirm on-chain.**
