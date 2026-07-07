import os
import httpx

class TokenizeService:

    def __init__(self) -> None:     # set data for connect to OpenSearch 
        self._host = os.environ["OPENSEARCH_HOST"]
        self._auth = (
            os.environ["OPENSEARCH_USER"],
            os.environ["OPENSEARCH_PASS"],
        )

    async def tokenize(self, text: str) -> str:
        client = httpx.AsyncClient(base_url=self._host, auth=self._auth, verify=False) 
        resp = await client.post("/_analyze", json={"tokenizer": "icu_tokenizer", "text": text})
        resp.raise_for_status()
        tokens = [t["token"] for t in resp.json().get("tokens", [])]
        return " ".join(tokens)
