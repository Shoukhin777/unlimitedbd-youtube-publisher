# UnlimitedBD YouTube Publisher

Created and owned by Shoukhin.

Prepare reviewed private YouTube video upload metadata and optionally submit one video through an explicitly authorized Google API client.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Review generated metadata. To upload a real video, install google-api-python-client and google-auth into a separate environment. Set YOUTUBE_ACCESS_TOKEN securely with an OAuth token authorized for the intended channel and youtube.upload scope. Use python tool.py example.json --upload VIDEO.mp4 only after reviewing the intended upload. The tool requests private visibility; verify final server state. It does not acquire consent or retry uncertain submissions. See Google's official YouTube Data API videos.insert and upload guides.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Video title, description, tags, category ID, explicit made-for-kids declaration and optional local video.

Output: Private videos.insert request payload or confirmed video ID from the official API.

Limitations: Private uploads only, no live upload without explicit --upload and separately authorized OAuth access token. No token acquisition, refresh, account linking, thumbnails or captions in this version. No automatic retries or mass upload. Official Google client is optional; quotas and verification apply.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Youtube #Oauth #VideoPublishing #Metadata #Automation #Python #OpenSource #UnlimitedbdLabs

## License

MIT. See LICENSE.
