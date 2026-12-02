# Post-trade confirmation demo

A read-only demo for one synthetic trade. LangChain extracts the trade terms from the confirmation PDF. Python checks them against a JSON booking stub and returns any differences with the source evidence. A single LangGraph node exposes the workflow on LangSmith.

The sample case `quantity_discrepancy` returns **1,200 shares confirmed vs 1,000 booked** for `DEMO-TRD-0001`. All data is fictional. The booking lookup is scoped to the fixed demo counterparty.

- [Synthetic trade confirmation](fixtures/demo-trade-confirmation.pdf)
- [Booking fixture](fixtures/demo-booking-fixture.json)
- [Interview proposal and whiteboard pack](docs/post-trade-whiteboard-pack.pdf)

## Run locally

Use Python 3.12 in a virtual environment.

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m app.workflow
```

The regression test stubs only the model response and exercises the actual PDF, booking fixture and graph. The live extraction in `python -m app.workflow` requires `OPENAI_API_KEY` in the environment. Set `TRADE_MODEL` to override the default `gpt-4.1-mini`.

## Deploy on LangSmith

Create an Agent Server from this repository, using `main` and the root `langgraph.json`. Set `OPENAI_API_KEY` as a deployment secret. The exported graph ID is `trade_check`.

Send the fixed demo case to the deployment's stateless run endpoint. The trade result is returned under `result`.

```sh
curl --fail-with-body --request POST "${LANGSMITH_DEPLOYMENT_URL%/}/runs/wait" \
  --header "Content-Type: application/json" \
  --header "X-Api-Key: ${LANGSMITH_API_KEY}" \
  --data '{"assistant_id":"trade_check","input":{"case_id":"quantity_discrepancy"}}'
```

The Lovable button can make this call from a server-side function using its stored deployment credentials. Display `result.outcome`, `result.confirmed_quantity`, `result.booked_quantity` and `result.source_evidence`.
