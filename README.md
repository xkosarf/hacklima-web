# hacklima-web

Statický web hacklima.sk. Push do `main` zostaví image, nahrá ho do GHCR a prepíše tag v `k8s/kustomization.yaml`. Argo CD potom nasadí novú verziu.

- `config.json`: meno, kontakt a údaje firmy. Kým je niečo prázdne, build zámerne zlyhá a nič sa nenasadí.
- `certs.json`: certifikáty. Obrázky odznakov patria do `site/badges/`, odkaz na overenie do `url`.
- `logo.svg`: logo v hlavičke. Ikony a náhľad pre zdieľanie sú v `site/`.
- `site/`: texty a vzhľad.
- `k8s/`: manifesty pre Argo CD.
- `deploy/hacklima-web-app.yaml`: Application, patrí do repa `k3s-gitops-argo`.

Náhľad: `python3 build.py --preview && python3 -m http.server -d dist`, potom otvor http://localhost:8000.
