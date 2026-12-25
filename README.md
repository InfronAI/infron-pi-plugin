# Infron for Pi

Four skills for building applications with [Infron](https://infron.ai/). They help your coding agent choose an API, write integration code and diagnose failed requests. Installation needs no API key and leaves your agent's model provider unchanged.

## Install

Install the [Pi package](https://docs.earendil.com/pi/latest/packages) directly from GitHub. It declares only skills and has no runtime dependencies or install scripts.

```sh
pi install git:github.com/InfronAI/infron-pi-plugin
pi list
```

Start Pi or run `/reload` in an existing session. Use a [skill command](https://docs.earendil.com/pi/latest/skills) for a quick check.

```text
/skill:infron-onboard Which skill handles embeddings? Answer without reading keys or making requests.
```

Expect `infron-llm`. The other commands are `/skill:infron-llm`, `/skill:infron-media` and `/skill:infron-search`. If you have older manual copies under `.agents/skills`, check for duplicate names.

### Update or remove

Use `pi update git:github.com/InfronAI/infron-pi-plugin` to update this package, then run `/reload`. Remove this package with `pi remove git:github.com/InfronAI/infron-pi-plugin`.

## Choose a skill

| Skill | Try asking |
| --- | --- |
| `infron-onboard` | Which Infron endpoint fits my model, and how should this service handle a 429? |
| `infron-llm` | Add Responses streaming and a test for a stream that ends early. |
| `infron-media` | Resume an Infron video job by task ID. Never submit the job twice. |
| `infron-search` | Extract these URLs with Tavily and report which pages failed. |

## Make a live request

Only live authenticated calls need an Infron key. Create one for the intended team in [API Keys](https://infron.ai/dashboard/apiKeys). Configure `INFRON_API_KEY` in your server environment or secret manager. Keep the value out of chat, client-side code, logs and Git.

Check the exact model and task suffix in [Models](https://infron.ai/models), then review pricing and [billing](https://infron.ai/dashboard/credits). Live requests can cost credits. A public model listing does not guarantee access for your key.

## Development

Run the offline checks with Python 3.10 or later from the repository root.

```sh
python3 -m unittest discover -s tests -v
```

Use the [Infron API guides](https://infron.ai/docs/overview/connect-an-agent-to-infron) and [documentation index](https://infronai.gitbook.io/docs/llms.txt) when updating examples. The tests check packaged files and request shapes offline. They do not verify live availability.

To try an unpublished checkout, run `pi install ./` from the package root and check `pi list`. Remove the local path with `pi remove ./` from the same directory.

The four skills come from [Infron for Codex 0.2.0](https://github.com/InfronAI/infron-codex-plugin/tree/afaac8106820d5cca10297ae17649d5b9ceb8dab/plugins/infron/skills). This package includes its own copies so installation works independently.

[MIT License](LICENSE)
