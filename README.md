# test_ops_mx_scan

A small sample shop, built to test security scanners.

> **Warning: this code is insecure on purpose.** Don't deploy it, don't run it on a machine or network that others can reach, and don't copy code from it. All data, keys and passwords are fake.

| Folder | Scan type | What it holds |
|---|---|---|
| `python-app/` | Source (SAST + SCA), secrets, container image, DAST | Flask web shop, two Dockerfiles, `openapi.yaml` |
| `java-services/` | Source (SAST + SCA) | Two Maven modules that share one parent POM |
| `node-web/` | Source (SAST + SCA) | Express front end with a lock file |
| `iac/` | Infrastructure as code | Terraform, CloudFormation and a Helm chart |
| `sbom/` | Bring-your-own SBOM | CycloneDX JSON file to upload |
| `ai-model/` | AI/ML model | A model file in pickle format, and the script that makes it |
| `mobile/` | Source only | Android source and manifest. A mobile scan needs a built APK |

There is no cloud account here, so a cloud account (CSPM) scan has nothing to read.

## Build the images

```bash
docker build -t shop-app:1.0 --build-arg REVISION=$(git rev-parse HEAD) python-app
docker build -t shop-worker:1.0 -f python-app/Dockerfile.worker python-app
```

## Run the app for a DAST scan

Keep it on your own machine. The port below is open to that machine only.

```bash
docker run --rm -p 127.0.0.1:8080:8080 shop-app:1.0
```

Never create the cloud resources in `iac/`. The files are for scanning only.
