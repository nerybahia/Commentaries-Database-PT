# Commentaries-Database-PT

Portuguese (pt-BR) translations for the [Commentaries-Database](https://github.com/HistoricalChristianFaith/Commentaries-Database), maintained by [Papiros da Verdade](https://papirosdaverdade.org).

Only excerpts from public-domain sources are translated here. Excerpts that the original repository includes under fair use are left out.

## Format

The folders and file names are the same as in the original repository. Each file has one `[[translation]]` block per translated quote:

```toml
[[translation]]
source_url = "https://historicalchristian.faith/by_father.php?file=..."
quote_hash = "0123456789abcdef"
review = "ai"
quote = '''
Texto em português.
'''
```

- `source_url`: the same value as in the original block.
- `quote_hash`: the first 16 hex digits of the SHA-256 of the English `quote`, parsed from the TOML, stripped of leading and trailing whitespace, and encoded as UTF-8.
- `review`: `ai` means machine translated, then corrected by an AI against the English. `human` means a person has also read it.

A translation belongs to the English block in the same file path with the same `source_url` and `quote_hash`. One file can have several blocks with the same `source_url`, so the hash is also what tells them apart.

## Finding outdated translations

With a clone of the original repository next to this one:

```
python check.py ../Commentaries-Database
```

It lists every translation whose English text changed or was removed.

## License

The translations and the script in this repository are released under [CC0 1.0 Universal](LICENSE). You may copy, modify and use them for any purpose, without asking for permission.
