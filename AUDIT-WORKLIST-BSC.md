# Audit Worklist — BNB Chain (new, unwatched)

**All new.** Every contract here was discovered by the authority-first sweep on BNB Chain and is **not** in `AUDIT-WORKLIST.md` (the 79 addresses already reported were excluded up front). 104 candidates, ranked by standing authority, biased toward **unwatched** — no source, no fame, no visible security presence — over TVL.

**Method.** Using the NodeReal BSC archive RPC, I pulled `Approval` events across the chain's blue-chip tokens (USDT, USDC, WBNB, BUSD, FDUSD, BTCB, ETH, CAKE, USD1, TUSD), aggregated by **spender**, and ranked by **distinct funded approvers**. I then removed the famous/watched set (PancakeSwap, Venus, 1inch, 0x, LiFi, Socket, KyberSwap, OpenOcean, bridges, Permit2, …), dropped Venus markets and EOAs, and confirmed each survivor on-chain (code size, balance, verified name via Sourcify, comptroller, interface hints, proxy→impl). Sweep total: **4,427 non-famous spenders**; this file is the resolved, unwatched top.

**Legend.** `approvers` = distinct funded wallets with a standing ERC-20 allowance to the contract (sampled → a lower bound). `BNB bal` = native balance held now. `UNVERIFIED` = no source on Sourcify (unreadable = unwatched). Shape numbers refer to the catalog (1 signature, 2 caller-identity, 3 thin-source pricing, 4 vault accounting, 5 free-to-manufacture, 6 live-state, 7 arbitrary-call+authority).

## Start here — highest-signal targets
- **`0x231bdd87ade0feb934a981f9a4442cc2bac110c8`** — **20,124** distinct approvers behind an **unverified** 1.2 KB contract. Nothing on this chain has more standing authority pointed at it. Decompile first.
- **`0x5c952063c7fc8610ffdb798152d69f0b9550762b`** — a 170-byte **minimal proxy holding 6,119 BNB** (+ `0x128463a6…` 2,528 BNB, `0xe2ce6ab8…` 1,823 BNB, `MetaWallet 0x233c5370…` 1,119 BNB). Money is on-chain right now.
- **CTF prediction-market system** (`CTFExchange`, `NegRiskCtfExchange`, `CTFExecutionEngine`, `ConditionalTokens`) — a Polymarket-style exchange settling **EIP-712 signed orders** (shape 1); one signature flaw drains the book.
- **`0x8932fe7726c1ee743f662f485c3e5a5d1d595f71`** — unverified shell over a **HyperlaneTokenBridge** impl holding **407 BNB** (bridge mint/release authority — shape 2/B).
- **`0x07964f135f276412b3182a3b2407b8dd45000000`** — `TransitSwapRouterV5` (prior-incident aggregator lineage), 2,343 approvers, holds 104 BNB (shape 7).


## A. Unverified, high standing authority — decompile  (51)

*No source anywhere; funded wallets still grant `transferFrom`. Decompile, find the pull/`call` path and who can trigger it. Unreadability = the unwatched signal.*

| address | approvers | BNB bal | code | name | implementation |
|---|--:|--:|--:|---|---|
| `0x231bdd87ade0feb934a981f9a4442cc2bac110c8` | 20124 | 0 | 1261 | UNVERIFIED |  |
| `0xa67c56d4fcec3effe8b45191dc9bba823f1dd17a` | 5521 | 0 | 352 | UNVERIFIED |  |
| `0xc107bebc94c03293e8eefc038bbb65b6306988c9` | 3614 | 0 | 705 | UNVERIFIED |  |
| `0x0791b65d9ab30d03425af32705bf219f58fd4894` | 2195 | 0 | 1558 | UNVERIFIED |  |
| `0xa96867d8a8d2fe135b7dcd036c30ec541c080b23` | 1036 | 0 | 1120 | UNVERIFIED |  |
| `0x993bcf4ff2d5a1c0f2f32bcb39e7cfc397a322d6` | 756 | 0 | 1120 | UNVERIFIED |  |
| `0x02dffc1cf93cafb3060d7712abb0bb1f3c3bb89b` | 437 | 0 | 5702 | UNVERIFIED |  |
| `0x6c2b66744678deb039a9281ff99f9155a40d90ac` | 399 | 0 | 141 | UNVERIFIED | 0x87e519a9c8bfb582e27335aa9fa84425f55bb927 |
| `0x6a52ba4c84b348faeae13ddc7a97b4f6af23913c` | 356 | 0 | 170 | UNVERIFIED | 0xbc8225ee96cf8661358cf1d50b849fc79ba1e854 |
| `0x296b00198dc7ec3410e12da814d9267bb8df506a` | 297 | 0 | 2227 | UNVERIFIED | 0x81d5a3a131b324a4f08fb921b183f46735b7d591 |
| `0x1a1ec25dc08e98e5e93f1104b5e5cdd298707d31` | 246 | 0 | 8471 | UNVERIFIED |  |
| `0xbcbe0856193c2d8f0302b64a04c74dfe972f83ce` | 190 | 0 | 2227 | UNVERIFIED | 0x73f59eda79b57c2342f8678b391101d151ddd795 |
| `0x3508dca95a64c9378cb07ef6f40553a50905372a` | 171 | 0 | 784 | UNVERIFIED | 0x9273156f389c477187853f79b87ec2fdae090455 |
| `0x7736b5b84caddb7661d250d10e60e31f3c905c99` | 150 | 0 | 1167 | UNVERIFIED | 0x72469dadf8941330e35f9941c0ba22e7aeb863b8 |
| `0xeef1138334c4f7f5b058002b81219048e04f7a2c` | 118 | 0 | 2227 | UNVERIFIED | 0xeca004fc47511615c1b055254d619e851734cc69 |
| `0x758905b399f4216e9e3ff791eea16c05c91a1a88` | 110 | 0 | 12277 | UNVERIFIED |  |
| `0x0ba6d224169bbfad4eb2d38c500d2c8e8ede696c` | 108 | 0.01 | 5556 | UNVERIFIED |  |
| `0x5e81431bc23c83d03b795c1b13fe44636d7942d4` | 95 | 0 | 2096 | UNVERIFIED | 0x9baea043c7475578ba13113eaa549991b39c9f81 |
| `0x7139dd70593b6c08138cf35d739b2d64cf55c770` | 86 | 0 | 12070 | UNVERIFIED |  |
| `0x74eca45ce2b07049f22de4dd13236cff842b9916` | 77 | 0 | 18915 | UNVERIFIED |  |
| `0x905bae168fe2353bb001d4f2f7e29cfd6d2c84b7` | 76 | 0 | 21686 | UNVERIFIED |  |
| `0xac96a2e8778d06022642e73f8ce7e3d2c9f24218` | 75 | 0 | 10105 | UNVERIFIED |  |
| `0x4495914832c9010e09fc2473359d3e2cbde61c1a` | 74 | 0 | 6796 | UNVERIFIED |  |
| `0x888888886619275d33c00d3bc62df94d700dcd42` | 69 | 0 | 1460 | UNVERIFIED | 0x369b9c02d655e0a04931c412e641a7b040fad1cf |
| `0x2c574d6508b364aad768ac9913bae2b600faf666` | 65 | 0 | 19193 | UNVERIFIED |  |
| `0x0beef63e476b85a77ca4d7612b6efe9c253d99be` | 64 | 0 | 11623 | UNVERIFIED |  |
| `0x48de55b9ef74377008b739070d7f32554fbb38ff` | 61 | 2.59 | 23 | UNVERIFIED |  |
| `0x5676367988904fdc749adc994686bbb1db2e2184` | 60 | 0 | 22647 | UNVERIFIED |  |
| `0xc2cb11bf8512da88ac2e3069ed722ffc1a2d9900` | 55 | 0 | 16404 | UNVERIFIED |  |
| `0xcb8ebebd2b4a03ab16a28021ad9ed50b125be618` | 54 | 0 | 1167 | UNVERIFIED | 0x96234ceff74bf1b631c985d34af8cd74c76418fc |
| `0xb44446b0c8e56988c34f7ff73ae904982b5fdda5` | 49 | 0 | 180 | UNVERIFIED |  |
| `0xd152f549545093347a162dce210e7293f1452150` | 48 | 0 | 1780 | UNVERIFIED |  |
| `0x6a6293cc73e67b8ae22dd183c5c2fd7a429df9e8` | 43 | 0 | 1101 | UNVERIFIED | 0x640bfaa9c5539c0834072d57ff03d34771e4d174 |
| `0xe9c76282045d9c7e32d49e95cc68c709b14f58e7` | 42 | 0 | 4972 | UNVERIFIED |  |
| `0x6bbc93b627c1b66f62f175bd907f9222f6fe6335` | 41 | 0 | 225 | UNVERIFIED | 0x26db50298843573dc578855f04a0731a552e67e0 |
| `0x5f6bbe0e4ff5a3aff19fe7cfbd39b0ba3837a025` | 38 | 0 | 2112 | UNVERIFIED |  |
| `0x413e4b6d7c2290541012f32eb508a07e87e03f03` | 36 | 0 | 24465 | UNVERIFIED |  |
| `0x47ebcf27421858d4019238620a44a4ea10ebb5d9` | 35 | 0 | 13252 | UNVERIFIED |  |
| `0x4b723b4e500d99493ed4003705bd7840927aea62` | 34 | 0 | 225 | UNVERIFIED | 0xfb93a36dadceae34b000bbd4824a4d653cb5f6e5 |
| `0xb3f18f75b4dd5da1263577dcf68089b5a0c8711c` | 34 | 0 | 15636 | UNVERIFIED |  |
| `0x1ec6b9875e04e8b4d6adfbea171b91eb62a9c314` | 31 | 0 | 225 | UNVERIFIED | 0x41d960f19ad8ab36420614030a1b17a0209021bc |
| `0x17183d6698017a7535acff7e55c81ad5826e2296` | 30 | 0 | 6857 | UNVERIFIED |  |
| `0xde30827dce32f45bf6adc49d6260529737b3cd81` | 30 | 0 | 1460 | UNVERIFIED | 0x06d1c2046b49ac307e23dace03fd1f7377243ebf |
| `0x1131350ea3fdd65f55b71c988271734a566b82b0` | 29 | 0 | 23574 | UNVERIFIED |  |
| `0x62f958aff3b087bcbc6ca0fce21c271b1270b0b9` | 29 | 0 | 11623 | UNVERIFIED |  |
| `0x67c4c1173d696dffcc680b4fce5504f19ddd7f97` | 27 | 0 | 212 | UNVERIFIED | 0xd9007f87951db6115d3a09da171c2133396d569c |
| `0x0015e4f59b3d91b7de4f6abfc93de9cc098fecce` | 25 | 0 | 2227 | UNVERIFIED | 0xc9278929f464adf90897bdedf27272b7c726302b |
| `0x0d662bf6942c323af5fbcd9248ba41f5a40cd627` | 25 | 0 | 16509 | UNVERIFIED |  |
| `0xc3d51f648ea8ef1e80ba8853251693e74cc235b2` | 25 | 0 | 225 | UNVERIFIED | 0x16a655201da218af4a3981e644fc5ae76722bb35 |
| `0x50c4e75a512f2a14a7b304787adf79c4531a5909` | 25 | 0 | 1469 | UNVERIFIED |  |
| `0x35403f41cd57e470ed7a8fa11bf0eaaf080d5392` | 25 | 0 | 11623 | UNVERIFIED |  |

## B. Contracts holding real BNB (proxies / wallets)  (5)

*Money is on-chain now. Resolve the implementation, read the withdrawal/settlement path and privileged movers. High-value first.*

| address | approvers | BNB bal | code | name | implementation |
|---|--:|--:|--:|---|---|
| `0x233c5370ccfb3cd7409d9a3fb98ab94de94cb4cd` | 201 | 1119.61 | 8632 | MetaWallet |  |
| `0x5c952063c7fc8610ffdb798152d69f0b9550762b` | 181 | 6119.68 | 170 | UNVERIFIED | 0x86a0e2142698b2349e6f68740febf067c318558a |
| `0xe2ce6ab80874fa9fa2aae65d277dd6b8e65c9de0` | 153 | 1823.29 | 2882 | TransparentUpgradeableProxy | 0x223b3e6cecec2e739f9ab40738af1b6f0b223d1a |
| `0x128463a60784c4d3f46c23af3f65ed859ba87974` | 93 | 2528.42 | 855 | ERC1967Proxy | 0xc01aefdaa49416fc8f68c6513ec5e6131d45c019 |
| `0x8932fe7726c1ee743f662f485c3e5a5d1d595f71` | 74 | 406.97 | 170 | UNVERIFIED | 0xc625deaabc944b503d81dd2f8b39f844c2b04791 (HyperlaneTokenBridge) |

## C. Prediction-market system (Polymarket-CTF style) — shape 1  (9)

*One system (CTFExchange + NegRisk adapter + ConditionalTokens + execution engine). It settles **EIP-712 signed orders** — audit order-hash field coverage, signer origin, replay/nonce, and the NegRisk conversion. One flaw = the whole exchange.*

| address | approvers | BNB bal | code | name | implementation |
|---|--:|--:|--:|---|---|
| `0x8bc070bedab741406f4b1eb65a72bee27894b689` | 4426 | 0 | 13403 | CTFExchange |  |
| `0x5f45344126d6488025b0b84a3a8189f2487a7246` | 622 | 0 | 17243 | CTFExecutionEngine |  |
| `0x6beb5a40c032afc305961162d8204cda16decfa5` | 616 | 0 | 13403 | CTFExchange |  |
| `0x8a289d458f5a134ba40015085a8f50ffb681b41d` | 287 | 0 | 13403 | NegRiskCtfExchange |  |
| `0x365fb81bd4a24d6303cd2f19c349de6894d8d58a` | 60 | 0 | 13403 | NegRiskCtfExchange |  |
| `0x22da1810b194ca018378464a58f6ac2b10c9d244` | 52 | 0 | 18229 | ConditionalTokens |  |
| `0x41dce1a4b8fb5e6327701750af6231b7cd0b2a40` | 39 | 0 | 18633 | YieldBearingNegRiskAdapter |  |
| `0x9400f8ad57e9e0f352345935d6d3175975eb1d9f` | 39 | 0 | 23238 | YieldBearingConditionalTokens |  |
| `0xc3cf7c252f65e0d8d88537df96569ae94a7f1a6e` | 38 | 0 | 18633 | NegRiskAdapter |  |

## D. Routers / approve-proxies / aggregators / diamonds — shape 7  (10)

*Pull an approved token then perform an outbound call. Audit whether the target/calldata is caller-controlled and any facet/route lacks auth. TransitSwap has a prior-incident lineage; the Permit2 here is a non-canonical fork.*

| address | approvers | BNB bal | code | name | implementation |
|---|--:|--:|--:|---|---|
| `0x07964f135f276412b3182a3b2407b8dd45000000` | 2343 | 104.68 | 24122 | TransitSwapRouterV5 |  |
| `0x2c34a2fb1d0b4f55de51e1d0bdefaddce6b7cdd6` | 1776 | 0 | 2133 | TokenApprove |  |
| `0x31c2f6fcff4f8759b3bd5bf0e1084a055615c768` | 1614 | 0 | 7020 | Permit2 |  |
| `0x40a1fe393a7f566f27df6ace18e6773be844dafc` | 460 | 0 | 23411 | Aggregator |  |
| `0xb971ef87ede563556b2ed4b1c0b0019111dd85d2` | 36 | 0 | 24497 | SwapRouter02 |  |
| `0xb685760ebd368a891f27ae547391f4e2a289895b` | 34 | 68.02 | 4503 | Bridgers |  |
| `0x6a000f20005980200259b80c5102003040001068` | 33 | 0 | 24562 | AugustusV6 |  |
| `0x337685fdab40d39bd02028545a4ffa7d287cc3e2` | 28 | 0.01 | 8840 | MayanForwarder2 |  |
| `0x32303ffcb9b6564c2b8a373433a043a7f17e4b37` | 26 | 15.89 | 241 | DeBoxOSDiamond |  |
| `0x20f6ee51340adeed01a59b0e65cb3703f3dc860c` | 25 | 0.01 | 8679 | DexAggregator |  |

## E. Price-feed / minimal-proxy clones — shape 3/6  (6)

*130-byte EIP-1167 clones exposing `priceFeed`. Fingerprint the mastercopy once; check the price source is not spot-manipulable and the configured pool/feed isn't `address(0)` (shape 6).*

| address | approvers | BNB bal | code | name | implementation |
|---|--:|--:|--:|---|---|
| `0x18afe03ad1556267e0c914da7b85a3c3d5e3fb08` | 186 | 0 | 130 | UNVERIFIED | 0xebcf04253c44e8a129379497967d03a6e6f03c82 |
| `0x75c93bd567997f51ab147c55796155a8ee6c656d` | 138 | 0 | 130 | UNVERIFIED | 0xf1caf71091886b23f50f133d7874f3ab505bdf5f |
| `0x80e100e0caf22179160173ed97ae703e95820f01` | 108 | 0 | 130 | UNVERIFIED | 0x6906e75314f3d0027e5a27af987fe2f0a110d6df |
| `0x61e4b8e0e31f5399e586955e3b8c2245b801203f` | 75 | 0 | 130 | UNVERIFIED | 0xcc2ef6609099bb883002facb42b6a30ae4f55736 |
| `0x8f73b65b4caaf64fba2af91cc5d4a2a1318e5d8c` | 56 | 0 | 134 | ERC1967Proxy | 0x9321587ea0dc8247f8f03e8696c047b2713bb79a (Moolah) |
| `0x7c20b3109b5b74f19ccc56f6f453b914ebb61e43` | 28 | 0 | 761 | UNVERIFIED | 0xb18cc09055a9950140c8123c73bd144809ad3235 |

## H. Upgradeable-proxy clones — resolve impl, then bucket  (11)

*Verified OZ/ERC1967 proxies whose logic wasn't named here. Resolve the implementation (given) and fingerprint; several share an impl (one flaw, N instances).*

| address | approvers | BNB bal | code | name | implementation |
|---|--:|--:|--:|---|---|
| `0x8366a748e02f730911cb5ab4fd049d2e1e0414b7` | 1293 | 0 | 1167 | TransparentUpgradeableProxy | 0x6487c244725c36ff8807568ece837717fd6f755d |
| `0xd36b6d646ac6e23672e9eedec558164c7f2d6deb` | 1160 | 0.04 | 2227 | TransparentUpgradeableProxy | 0x81d5a3a131b324a4f08fb921b183f46735b7d591 |
| `0x20042403d6e98a393b0d51a1e4a871637dc573b0` | 880 | 0 | 761 | TransparentUpgradeableProxy | 0x90a60f2ad370d94bec58b175c9eef965048073be |
| `0x1de460f363af910f51726def188f9004276bf4bc` | 826 | 0 | 2227 | TransparentUpgradeableProxy | 0x2b06f19e5837f22f3c22372e6af4b1c639826aae |
| `0x6a7054e68b9335c31b75a4c67d2d6b5c819119b1` | 333 | 0 | 793 | TransparentUpgradeableProxy | 0x3d5f14617283c3d074014cfb51cf10dae50554cc |
| `0x004202d0b1759bcdbd939bc5a2bfbceed9dd34b1` | 193 | 0 | 1059 | TransparentUpgradeableProxy | 0xadf10a038b1cb7db7c69897c4912070cdf4ae3ee |
| `0x5f47bb86672e60ae418033d637590783dc2ae752` | 164 | 0 | 1167 | TransparentUpgradeableProxy | 0x7d3e53bc50e7e9495362e335f8afea0230c60199 |
| `0x2d656a263e3fa1f1309260c9bfda55d2c97fa598` | 104 | 0 | 758 | TransparentUpgradeableProxy | 0xb88d59d00b134d99f58ccc4edfaf7885bc7c063b |
| `0x6807dc923806fe8fd134338eabca509979a7e0cb` | 63 | 0 | 1933 | InitializableImmutableAdminUpgradeabilityProxy | 0x5e2b0fcc5b9734c7ec0a03401ee9e6805f783b6d (PoolInstance) |
| `0x4e8e101924ede233c13e2d8622dc8aed2872d505` | 47 | 0 | 680 | ERC1967Proxy | 0xc7b7029373f504949553106c9eb2dafdd48ef086 |
| `0x3cd6fb6b0cddd3610f0f4769aa7bb686cd4a4b55` | 31 | 0.3 | 2227 | TransparentUpgradeableProxy | 0x1d85a38d4a3ea8a6ae74f185a1df267704e7a748 |

## I. Named singletons — each its own protocol  (12)

*Verified but obscure protocols (MLM/matrix, staking, miner pools, OS diamonds). Read the custom money logic; matrix/miner names often hide free-to-manufacture (shape 5).*

| address | approvers | BNB bal | code | name | implementation |
|---|--:|--:|--:|---|---|
| `0xd6759d47fccdef7b8e318479cec4d128366f2a44` | 518 | 0 | 13123 | BTitanXMatrix |  |
| `0x709de0b97e369661c99ad54f2b858139897d3dba` | 207 | 0 | 12062 | Proxy |  |
| `0x72212f35ac448fe7763aa1bfdb360193fa098e52` | 190 | 0 | 9927 | Staking |  |
| `0x38070c0fa3fe4702dac19c1a2d9c9d6cedfc99f2` | 182 | 0 | 19232 | TetherOceanV3 |  |
| `0x1ad09b043e0fe59243c9a18ee1c855bd7792cd29` | 179 | 0 | 13662 | VowUnity |  |
| `0x7b8a01b39d58278b5de7e48c8449c9f4f5170613` | 79 | 0 | 24384 | NonfungiblePositionManager |  |
| `0xa6ded7a466a36e1eec4177d4243eaba46d9cc07a` | 59 | 0 | 16103 | MinerPool |  |
| `0xc886e67f1b20554ba487959dc0a1ee647f7d5258` | 52 | 0 | 18310 | MINTORA |  |
| `0xfeadb005ccb105c8b34c3b9ce6906b3d403c5700` | 41 | 0 | 23396 | tradexdefi |  |
| `0xb4acbc082b5e7ded571c98ee4257778a9d784b36` | 40 | 0 | 24351 | V3Utils |  |
| `0x8773af45b12e8125ed86ffa07cdc875824815989` | 34 | 0 | 14898 | GANA |  |
| `0xc90e5785632daab9cb61f5050da393090541a76d` | 33 | 0 | 19936 | TURBOLOOP |  |


---

## Honest caveats
- **Unverified = logic unread.** For the `UNVERIFIED` rows I measured authority, not behavior — the shape is a hypothesis until decompiled. That's the point (unwatched), but it caps certainty.
- **Creation dates are not pinned.** BNB Chain has no free creation-date API; age isn't included. Pull it from bscscan per contract if it matters.
- **Approver counts are sampled lower bounds** (small windows across ~1 month; the 50k-logs/query cap forces sampling).
- **Some rows may be benign.** A standing-approval sink is a *candidate*, not a finding; a few verified singletons could be legitimate and fine. Triage top-down.
- **Not exhaustive.** Only blue-chip token approvals were indexed; approvals in long-tail tokens (often the mispriced ones) aren't counted here. Deeper token coverage would surface more.
- Famous infra that the sweep surfaced was identified and dropped (Pimlico paymaster, 0x AllowanceHolder, MetaMask MetaBridge, CoW `GPv2VaultRelayer`, Relay `RelayApprovalProxyV3`, Venus markets).
