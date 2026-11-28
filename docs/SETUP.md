# Configurazione di GitHub e AWS (per i maintainer)

Tutto ciò che non si può mettere in un file del repo va fatto a mano una volta sola. Segui l'ordine.

## 1. Organizzazione `Naturae-wiki`

- [ ] **Settings → Authentication security**: *Require two-factor authentication*.
- [ ] **Settings → Member privileges**: Base permissions = **Read**.
- [ ] **Teams**: crea `maintainers` e `reviewers`.
- [ ] Nel repo `naturae`, **Settings → Collaborators and teams**: `maintainers` con ruolo **Admin**, `reviewers` con ruolo **Write**. Il ruolo Write serve perché le approvazioni dei code owner contino. Le scritture dirette su `main` restano bloccate dal ruleset.
- [ ] In `.github/reviewers.yml` sostituisci il segnaposto con il tuo username.

## 2. Repo `naturae`

- [ ] **Settings → General**: abilita *Discussions* e *Issues*. Nei *Pull Requests* lascia solo **Allow squash merging** e attiva *Automatically delete head branches*.
- [ ] **Discussions**: categorie "Domande", "Errata", "Proposte", "Annunci".
- [ ] **Settings → Rules → Rulesets → New → Import a ruleset**: importa `.github/rulesets/main.json`.
  - Il bypass per gli *Organization admin* in modalità `pull_request` ti permette di fare merge delle tue PR finché sei l'unico revisore: GitHub non permette di approvare le proprie PR. Si passa sempre da una PR, non si pusha mai su `main`. Quando ci sono altri revisori, togli il bypass.
  - Lo status check `validate` sarà selezionabile dopo la prima esecuzione del workflow.
- [ ] **Settings → Actions → General**:
  - *Fork pull request workflows from outside collaborators*: **Require approval for all external contributors**.
  - *Workflow permissions*: **Read repository contents** e disattiva *Allow GitHub Actions to create and approve pull requests*.
- [ ] Label: `bash scripts/setup-labels.sh`, con la GitHub CLI autenticata.
- [ ] **Projects** (a livello di org): crea "Revisione" con le colonne *AI draft → In review → Reviewed*. Nei *Workflows* del Project attiva *Auto-add to project* per le PR con label `ai-generated` o `needs-review`.

## 3. GitHub App per gli agenti: `naturae-agent`

**Org Settings → Developer settings → GitHub Apps → New**
- Webhook disattivato.
- Permessi repository: *Contents* Read & write, *Pull requests* Read & write, *Issues* Read & write, *Metadata* Read. **Nessun** permesso di amministrazione.
- Installala solo su `naturae`. Non va né nella lista di bypass del ruleset né in `reviewers.yml`.
- Gli agenti creano branch `ai/<argomento>` e aprono PR con label `ai-generated`. La CI blocca le PR da branch `ai/*` o da autori `*[bot]` senza quella label.

## 4. GitHub App per il CI: `naturae-ci`

Serve solo a `notify-site.yml` per avvisare il repo privato del sito.
- Permessi repository: *Contents* Read & write (necessario per `repository_dispatch`), *Metadata* Read.
- Installala **solo sul repo del sito**.
- Nel repo `naturae`:
  - **Variables**: `CI_APP_ID` = App ID, `SITE_REPO` = nome del repo del sito (senza owner). Il repo del sito deve stare nell'org `Naturae-wiki`.
  - **Secrets**: `CI_APP_KEY` = chiave privata (.pem) dell'app.

## 5. AWS: OIDC al posto delle chiavi

Una volta per account: **IAM → Identity providers → Add provider → OpenID Connect**
- Provider URL `https://token.actions.githubusercontent.com`, audience `sts.amazonaws.com`.

### Ruolo `naturae-deploy` (lo usa il repo privato del sito)

Trust policy:

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Principal": { "Federated": "arn:aws:iam::<ACCOUNT_ID>:oidc-provider/token.actions.githubusercontent.com" },
    "Action": "sts:AssumeRoleWithWebIdentity",
    "Condition": {
      "StringEquals": {
        "token.actions.githubusercontent.com:aud": "sts.amazonaws.com",
        "token.actions.githubusercontent.com:sub": "repo:Naturae-wiki/<REPO_SITO>:ref:refs/heads/main"
      }
    }
  }]
}
```

Permessi:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    { "Effect": "Allow", "Action": ["s3:ListBucket"], "Resource": "arn:aws:s3:::<BUCKET_SITO>" },
    { "Effect": "Allow", "Action": ["s3:PutObject", "s3:DeleteObject", "s3:GetObject"], "Resource": "arn:aws:s3:::<BUCKET_SITO>/*" },
    { "Effect": "Allow", "Action": ["cloudfront:CreateInvalidation"], "Resource": "arn:aws:cloudfront::<ACCOUNT_ID>:distribution/<DISTRIBUTION_ID>" }
  ]
}
```

Un esempio di workflow per il repo del sito è in [site-workflow-example.yml](site-workflow-example.yml).

### Ruolo `naturae-embed` (lo usa `embed.yml` in questo repo)

Trust policy uguale a quella sopra, con `sub` = `repo:Naturae-wiki/naturae:ref:refs/heads/main`.

Permessi:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    { "Effect": "Allow",
      "Action": ["s3vectors:PutVectors", "s3vectors:DeleteVectors", "s3vectors:ListVectors", "s3vectors:GetVectors"],
      "Resource": "arn:aws:s3vectors:<REGION>:<ACCOUNT_ID>:bucket/<VECTOR_BUCKET>/index/<VECTOR_INDEX>" },
    { "Effect": "Allow",
      "Action": ["bedrock:InvokeModel"],
      "Resource": "arn:aws:bedrock:<BEDROCK_REGION>::foundation-model/amazon.titan-embed-text-v2:0" }
  ]
}
```

Indice S3 Vectors: dimensione 1024, metrica cosine, `nonFilterableMetadataKeys: ["text"]`, così il testo del chunk non pesa sul limite dei metadata filtrabili. Prima di scegliere `BEDROCK_REGION`, verifica in quale regione il modello di embedding è disponibile.

Variabili del repo `naturae` da impostare quando l'API è pronta: `EMBED_ENABLED=true`, `AWS_EMBED_ROLE_ARN`, `AWS_REGION`, `VECTOR_BUCKET`, `VECTOR_INDEX`, `BEDROCK_REGION`, `EMBED_MODEL_ID` (facoltativa). Prova prima in locale con `python scripts/embed.py --dry-run`.

## 6. Nota sul repo privato del sito

Sul piano Free dell'org, rulesets e branch protection non si applicano ai repo privati. Finché ci lavori solo tu va bene così. Se un giorno ci lavoreranno altre persone, valuta il piano Team.
