# Choose a free CC0 chair GLB from a contact sheet

Use the [Horrd REST API](https://horrd.com/developers/) from a shell with curl and jq. Start in a new folder. Search, previews and file metadata need no API key and use no file downloads.

## 1. Save the results and numbered preview

```sh
(
  set -e
  curl -fsS 'https://horrd.com/v1/assets?kind=Model&provider=horrd&q=chair&limit=8' -o chairs.json
  sheet=$(jq -er '.contactSheets[0] // error("No results")' chairs.json)
  curl -fsS "$sheet" -o chairs.jpg
  jq -r '.items | to_entries[] | [.key + 1, .value.title] | @tsv' chairs.json
)
```

Open `chairs.jpg`. The first picture is 1, while the JSON array starts at 0. Use the same saved results for the next step. A later search can change the order.

## 2. Resolve the selected model

Set `pick` to a preview number. This prints the model page, license, GLB size in bytes, download URL and SHA-256 checksum without fetching the model.

```sh
(
  set -e
  pick=1
  id=$(jq -er --argjson n "$pick" '
    if ($n | type) == "number" and $n == ($n | floor)
      and $n >= 1 and $n <= (.items | length)
    then .items[$n - 1].id
    else error("Choose a number shown on the sheet") end' chairs.json)
  curl -fsS "https://horrd.com/v1/assets/$id" -o selected.json
  jq -e --arg id "$id" '
    select(.id == $id and .license == "CC0-1.0" and .files.GLB.url)
    | {id, page, license, glb: (.files.GLB | {bytes, url, sha256})}' selected.json
)
```

## 3. Optional download

Check [your remaining allowance](https://horrd.com/v1/quota) from the connection that will download the model. Each transfer consumes one file allowance when it starts. Run this only after step 2 succeeds and you have checked the size and license.

```sh
(
  set -e
  url=$(jq -er 'select(.license == "CC0-1.0") | .files.GLB.url' selected.json)
  curl -fsSL "$url" -o chair.glb
  jq -er '.files.GLB.sha256 + "  chair.glb"' selected.json | shasum -a 256 -c -
)
```

On Linux you can replace `shasum -a 256` with `sha256sum`. If verification fails, discard the file and recheck the metadata before retrying. Keep the selected ID and checksum with your project. For a coordinated set, browse [20 CC0 chairs](https://horrd.com/packs/cc0-chairs/).
