# Historical comparators

`compare_lineage.py` exports three immutable source trees into separate empty directories and builds only the TAGE-linked `cbp` target. Supply the integrated full SHA to replay a particular experiment. The script requires all four Task 3 revisions among that commit's ancestors. Historical builds produce a separate diagnostic evidence format and have no path into the executable campaign manifest. [Source reconstruction](../../forensic/lineage/README.md) · [Comparison driver](compare_lineage.py)

| Model | Source | Coverage |
|---|---|---|
| Pristine CBP2025 | `ramisheikh/cbp2025@607496629452740887dc1b90a46834cc90dda1e0` | Stock TAGE + default stride and directed ALU controls. The CLI always enables stride at default settings and offers no disable flag. |
| Original project | `Aidan-Liaw/ece752-bfetch@9dd961f14ff42f6145f684d0d5489df379c98d49` | First imported B-Fetch tree. No-prefetch and default stride. Its source equals the simulator subtree of the later 1700180 baseline. |
| Integrated | Exact assigned-branch commit supplied to runner | Same inputs, named controls and complete output. Use the native campaign path for measured-region paired comparisons. |

From the project root, a bare upstream clone supplies objects only. All workloads come from the pinned project Git blobs or the original forensic trace generator.

```bash
set -euo pipefail
s=$(mktemp -d)
git clone --bare https://github.com/ramisheikh/cbp2025.git "$s/cbp.git"
revision=$(git rev-parse HEAD)
python3 remediation/integration/compare_lineage.py --upstream "$s/cbp.git" \
    --integrated "$revision" --output "$s/lineage.json.gz"
python3 remediation/integration/tests/forensic_scheduler.py
```

Each record includes source tree, compiler, build output, actual ELF digest, compressed and decoded trace digests, argv, exit status, instruction count and full diagnostic stdout/stderr. A completed run requires the expected retirement count and EOF. The bundled modes use modeled core penalties, a cold start and the legacy total through EOF. The four synthetic chains have no memory references. Comparisons include register-slot permutations and a dependency-free negative control on the same model. A changed total across revisions cannot assign a cycle effect to one change. Fetch, memory and training contracts vary by revision.

## Direct controls

At both historical revisions, pristine rebuilds gave 338,411 INT and 192,691 FP cycles with stride. On the import, disabling stride gave 368,526 and 196,936 cycles. Thirty-two slow ALU instructions with a RAW dependence in slot A needed 138 cycles. Moving the dependence to B or C while placing the zero register in A collapsed execution to 15 cycles. An independent 32-instruction one-cycle-operation control took 12. These are measured cold-to-EOF local observations. [Commands, inputs and process output](evidence/historical-lineage.json.gz) · [Original operand dossier](../../forensic/operands/README.md)

The unchanged forensic scheduler program accepted 16 cycle-333 reservations in the original eight-lane code and eight in the integrated calendar. Advancing its base to 521 freed cycle 776 prematurely in the original. The integrated calendar correctly returned 777 as the next available cycle. The 2,048 no-growth checks passed in both arms. [Direct fresh witness output](evidence/forensic-scheduler.txt)
