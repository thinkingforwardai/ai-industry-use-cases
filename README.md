# AI Industry Use Cases

Search 70 documented workflows from seven industries by problem, metric, owner or operating constraint.

A local tool from [Thinking Forward](https://thinkingforward.ai/). Python 3.10 or later. No packages, API keys, model calls or telemetry.

## Try it

```sh
git clone https://github.com/thinkingforwardai/ai-industry-use-cases.git
cd ai-industry-use-cases
python3 tool.py --industry manufacturing --query "scrap rate" --json
```

Run `python3 tool.py` to list every example. Add `--industry` manufacturing or `--query` "scrap rate" to narrow the results. Add `--json` for the complete matching records. The dataset is a snapshot of the public Thinking Forward catalog. All examples describe potential pilots. They do not establish measured client results or a legal standard. The URL on each record links to the original workflow.

## Example output

```text
[
  {
    "name": "Root-cause analysis",
    "industry": "Manufacturing",
    "provider": "Thinking Forward",
    "type": "Illustrative use case",
    "problem": "Another lot fails for a familiar reason. Quality reopens the complaint and production sorts the material again.",
    "solution": "Link defects to lot, shift and machine records. Help the quality engineer identify a likely cause and test a corrective action before the next run.",
    "requiredData": "Traceable lot identifiers, machine logs and confirmed defect codes from production and quality records.",
    "safeguards": "Customer quality. Fewer scrapped parts must not create extra rework or customer complaints.",
    "firstStep": "Select one repeat fault. Trace rejected units, recovery credits and later occurrences to their original lots.",
    "kpi": "Scrap rate",
    "owner": "Production manager",
    "validation": "Compare subsequent matched lots. Deduct sorting costs and recovery credits, and count the same avoided loss only once.",
    "url": "https://thinkingforward.ai/manufacturing/quality/"
  }
]
```

## Use your own data

Copy [workflows.json](workflows.json) to a location outside this checkout. Keep identifiers anonymous. Run from the repository root.

```sh
python3 tool.py ../input.json
python3 -m unittest discover -s tests
```

Exit code 2 means invalid input. A valid run returns 0.

## Resources

- [AI Agents in Financial Services](https://thinkingforward.ai/knowledge/agents-in-financial-services/)
- [Service catalog and industry sources](https://thinkingforward.ai/agents/catalog.json)
- [MIT license](LICENSE)

The examples illustrate the method. Verify assumptions with the people who operate the workflow.
