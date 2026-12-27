# Trend Responsive Social Poster: Draft Posts from Trends

A small Python experiment that reads a prepared JSON list of trending topics and a brand persona, then asks a language model to choose one relevant trend and draft a single social post with hashtags.

Full write-up: https://muhammadrauf.com/ai-social-media-post-generator-trending-topics-python/

## Scope, read first

This does not fetch live trends, publish, schedule, or check platform limits. The bundled trend file is hand written sample data. Without the package or API key it returns a fixed mock post, even for empty or wrong shaped trends, and exits with success. Brand safety is a prompt instruction, not a filter in code. Review every draft before use.

## Features

- Reads trending topics from a JSON file
- Takes a brand persona from the command line
- Prompt asks for one relevant trend, unsafe trends ignored, 2 to 3 hashtags
- Prints one draft post between banner lines
- Bundled sample trends for a technology startup scenario

## Installation

```bash
git clone https://github.com/muhammadrauf786/Trend-Responsive-Social-Poster.git
cd Trend-Responsive-Social-Poster
pip install -r requirements.txt
python src/social_agent.py --trends trends.json --persona "A playful and tech-savvy startup building AI tools."
```

Set OPENAI_API_KEY in your environment for a live draft. Python 3.9 or newer.

## Testing

```bash
python -m unittest discover -s tests -v
```

One import test exists and passed in the 2026-12-27 check. Probes that day found the fixed mock for empty, object, null, and string trends, clear failure for missing or malformed files, trend and persona instructions passed into the prompt unchanged, and model errors returned as post text. Live draft quality was not verified because the package was unavailable in the check environment.

## Limitations

- No live trend fetching: input is a prepared JSON file with no source, time, region, or expiry
- No publishing, scheduling, approval workflow, or platform selection
- Brand safety only as a prompt line: no block list, classifier, or second check
- Trend shape and volume unvalidated: object, null, and string JSON are accepted
- Fixed mock post without package or key, success exit code
- Model errors printed as the generated post, success exit code
- No selected trend explanation, character count, or hashtag validation
- Persona is one free text sentence: no banned words, examples, or claim rules
- Unpinned openai dependency, hardcoded older model, mixed old and new client setup, no timeout or retry

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Honest placeholder errors, trend schema, executable brand safety, and an approval packet are the highest value first fixes.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
