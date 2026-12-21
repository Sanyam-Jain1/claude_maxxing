Runs: 376


### Token accuracy (%), central characters only, clean (best possible ≈ 100%, chance ≈ 7%)

| n | oracle | broad | broad+ | cross | cross_rev |
|---|---|---|---|---|---|
| 100 | 100 | 58 | 77 | 45 | 33 |
| 200 | 100 | 80 | 76 | 35 | 42 |
| 400 | 100 | 81 | 87 | 40 | 37 |
| 800 | 100 | 86 | 86 | 41 | 41 |
| 1600 | 100 | 85 | 89 | 38 | 51 |

### Token accuracy (%), central characters only, moderate (best possible ≈ 92%, chance ≈ 7%)

| n | oracle | broad | broad+ | cross | cross_rev |
|---|---|---|---|---|---|
| 100 | 90 | 64 | 67 | 32 | 42 |
| 200 | 92 | 64 | 65 | 29 | 39 |
| 400 | 95 | 79 | 76 | 34 | 39 |
| 800 | 92 | 66 | 76 | 40 | 42 |
| 1600 | 89 | 59 | 65 | 22 | 49 |

### Token accuracy (%), central characters only, realistic (best possible ≈ 84%, chance ≈ 7%)

| n | oracle | broad | broad+ | cross | cross_rev |
|---|---|---|---|---|---|
| 100 | 79 | 43 | 53 | 35 | 37 |
| 200 | 81 | 51 | 50 | 31 | 33 |
| 400 | 83 | 56 | 59 | 26 | 38 |
| 800 | 86 | 70 | 72 | 32 | 38 |
| 1600 | 85 | 75 | 76 | 25 | 35 |

### Token accuracy (%), central characters only, harsh (best possible ≈ 73%, chance ≈ 7%)

| n | oracle | broad | broad+ | cross | cross_rev |
|---|---|---|---|---|---|
| 100 | 46 | 35 | 42 | 27 | 20 |
| 200 | 69 | 45 | 50 | 19 | 28 |
| 400 | 74 | 55 | 53 | 20 | 27 |
| 800 | 72 | 62 | 63 | 21 | 28 |
| 1600 | 73 | 58 | 60 | 32 | 39 |

### Realistic noise: other metrics (%), averaged over n

| metric | oracle | broad | broad+ | cross | cross_rev |
|---|---|---|---|---|---|
| EM tokens | 83 | 59 | 62 | 30 | 36 |
| EM top-10 signs | 98 | 72 | 78 | 35 | 43 |
| EM sign types (n≥5) | 92 | 47 | 50 | 23 | 27 |
| names fully right | 42 | 14 | 15 | 1 | 2 |
| frequency-rank baseline | 10 | 12 | 12 | 9 | 16 |
| EM started from true key | 83 | 70 | 71 | 52 | 60 |

### Identifiability: mean log-lik per token of EM key minus true key (> 0 means the decoder's objective prefers a wrong key)

| noise | oracle | broad | broad+ | cross | cross_rev |
|---|---|---|---|---|---|
| clean | +0.012 | +0.166 | +0.161 | +0.412 | +0.254 |
| moderate | +0.030 | +0.147 | +0.143 | +0.352 | +0.211 |
| realistic | +0.041 | +0.142 | +0.136 | +0.294 | +0.187 |
| harsh | +0.053 | +0.125 | +0.119 | +0.235 | +0.164 |

### Detectability: log-lik per token, real corpus minus shuffled null (> 0 means structure is detectable)

| noise | oracle | broad | broad+ | cross | cross_rev |
|---|---|---|---|---|---|
| clean | +0.535 | +0.297 | +0.301 | +0.312 | +0.253 |
| moderate | +0.414 | +0.236 | +0.239 | +0.254 | +0.208 |
| realistic | +0.322 | +0.196 | +0.198 | +0.205 | +0.171 |
| harsh | +0.209 | +0.136 | +0.137 | +0.142 | +0.118 |

### Does transcribing the flourishes help? token accuracy (%)

| condition | oracle | broad | broad+ | cross | cross_rev |
|---|---|---|---|---|---|
| clean n=200 main | 100 | 81 | 74 | 39 | 49 |
| clean n=200 main+fl | 100 | 78 | 91 | 37 | 60 |
| clean n=800 main | 100 | 87 | 87 | 48 | 48 |
| clean n=800 main+fl | 100 | 96 | 92 | 54 | 62 |
| realistic n=200 main | 79 | 53 | 51 | 29 | 39 |
| realistic n=200 main+fl | 80 | 42 | 69 | 42 | 39 |
| realistic n=800 main | 86 | 68 | 69 | 34 | 35 |
| realistic n=800 main+fl | 86 | 79 | 81 | 25 | 53 |

### Attested names resampled (names repeat), token accuracy (%)

| condition | oracle | broad | cross |
|---|---|---|---|
| clean n=200 | 100 | 83 | 31 |
| clean n=800 | 100 | 80 | 42 |
| realistic n=200 | 84 | 62 | 22 |
| realistic n=800 | 84 | 72 | 25 |
