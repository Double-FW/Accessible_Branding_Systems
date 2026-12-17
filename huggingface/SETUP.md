# Sync Accessible Branding Systems to Hugging Face

This is a one-way structured export from [GitHub](https://github.com/Double-FW/Accessible_Branding_Systems) to [Hugging Face](https://huggingface.co/datasets/GarethFW/Accessible_Branding_Systems). GitHub remains the authoring source. The allowlist includes 37 Markdown and JSON files, covering all 23 branding guides, Customer Experience, governance, provenance and navigation. Linked repositories are not fetched. Source text, front matter, qualifications and rights context are preserved; a published collection is not validated customer evidence or a trained model.

## 1. Create the token

Open [Hugging Face access tokens](https://huggingface.co/settings/tokens). Select **Create new token**, choose **Fine-grained**, name it `accessible-branding-github-sync` and restrict read/write repository-content access to `GarethFW/Accessible_Branding_Systems`. Create and copy it.

**Expected outcome:** a token for this dataset. Do not put it in files, chat or commits.

## 2. Save the GitHub settings

At [Actions secrets](https://github.com/Double-FW/Accessible_Branding_Systems/settings/secrets/actions), create a repository secret named `HF_TOKEN` containing the token.

At [Actions variables](https://github.com/Double-FW/Accessible_Branding_Systems/settings/variables/actions), create `HF_DATASET_ID` with value `GarethFW/Accessible_Branding_Systems`.

**Expected outcome:** both names are listed; the token value stays hidden.

## 3. Copy the six files to main

These files are supplied on the `manual-huggingface-sync-files` branch. For each, select **Copy raw file**, then return to `main` and select **Add file → Create new file**. Enter the complete path, paste the contents and commit. Add the workflow last.

| Complete path | Supplied file |
| --- | --- |
| `scripts/sync_huggingface.py` | [Exporter](../scripts/sync_huggingface.py) |
| `tests/test_sync_huggingface.py` | [Tests](../tests/test_sync_huggingface.py) |
| `huggingface/export-config.json` | [Allowlist and destination](export-config.json) |
| `huggingface/requirements.txt` | [Publishing dependency](requirements.txt) |
| `huggingface/SETUP.md` | [These instructions](SETUP.md) |
| `.github/workflows/huggingface-sync.yml` | [Workflow](../.github/workflows/huggingface-sync.yml) |

Alternatively, create and review one pull request from that branch, then merge it yourself.

**Expected outcome:** all six files are on main. No manual upload of guidance to Hugging Face is needed.

## 4. Run and verify

Open [the sync workflow](https://github.com/Double-FW/Accessible_Branding_Systems/actions/workflows/huggingface-sync.yml). Select **Run workflow → main → Run workflow**. Open the run and check that tests, build and publish succeed.

Open [Hugging Face Files and versions](https://huggingface.co/datasets/GarethFW/Accessible_Branding_Systems/tree/main). Check `README.md`, `LICENSE`, `documents.jsonl`, `knowledge_chunks.jsonl`, `provenance.json`, `record_schema.json` and `export_manifest.json`. Compare the source commit in `provenance.json` with the build log.

**Expected outcome:** a green run and a source-traceable dataset. A repeated run at the same source revision makes no additional commit.

## 5. Ongoing operation

Runs are scheduled on Mondays at **07:23 UTC**: 07:23 GMT or 08:23 BST. GitHub can delay jobs. Continue editing guidance in GitHub. Review and add new files to the allowlist before exporting them. Old managed records are replaced with the latest approved snapshot; unrelated Hugging Face files and visibility are preserved. Downloads, indexes and trained models do not update automatically.

## If a run fails

- Missing workflow: confirm that the workflow is on main and Actions is enabled.
- Wrong destination: check the exact `HF_DATASET_ID` above.
- HTTP 401/403: review token access, scope and the saved `HF_TOKEN`.
- Existing card or provenance needs review: the publisher has refused to replace unrecognised managed content. Inspect the destination and history.
- Source visibility or licence: the publisher requires the approved public source and its MIT notice. Underlying material retains its own rights.
- Destination changed during upload: inspect the latest destination revision, then rerun.

Tokens, live permissions, upload and Dataset Viewer behaviour need first-run verification. An exporter test does not prove customer outcomes, legal compliance or third-party rights clearance.
