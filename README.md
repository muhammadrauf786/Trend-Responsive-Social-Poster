# Smart Social Poster Agent (Trend Responsive Social Poster)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
The Smart Social Poster Agent automates the creation of contextual, brand-safe social media content. By analyzing a list of current internet trends, it selects a topic relevant to your brand persona and drafts an engaging post optimized with hashtags.

## Features
- **Trend Analysis:** Ingests JSON data simulating live social media trends.
- **Brand Persona Alignment:** Adapts its tone and topic selection based on a provided brand persona.
- **Brand Safety Filter:** Prompt constraints ensure controversial or offensive trends are avoided.
- **Ready-to-Post Output:** Generates clean text with appropriate hashtags.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run the script, passing your brand persona:
```bash
python src/social_agent.py --trends trends.json --persona "A playful and tech-savvy startup building AI tools."
```
