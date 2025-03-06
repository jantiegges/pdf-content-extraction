# docsynth WestAI branch
# 🚀 DocLayout-YOLO Setup-Anleitung

## 🛠 Voraussetzungen
- **Python** (empfohlen: Version 3.10 oder höher) → [Download](https://www.python.org/downloads/)
- **pip** (zum Installieren der Abhängigkeiten)
- **conda** (optional, falls eine isolierte Umgebung benötigt wird) → [Download](https://docs.conda.io/en/latest/miniconda.html)

---

## 📂 Projektstruktur
```
DocLayout-YOLO/
│── models/                     # Vortrainierte Modelle
│── assets/example/             # Beispielbilder
│── demo.py                     # Skript zur Inferenz
│── doclayout_yolo/             # Hauptbibliothek
│── README.md                   # Dokumentation
```

---

## 🔧 Installation & Einrichtung

1. **Python-Umgebung einrichten (optional mit conda)**
   ```sh
   conda create -n doclayout_yolo python=3.10
   conda activate doclayout_yolo
   ```

2. **Repository klonen und Abhängigkeiten installieren**
   ```sh
   git clone https://github.com/opendatalab/DocLayout-YOLO.git
   cd DocLayout-YOLO
   pip install -e .
   ```

3. **Alternativ: Paket direkt mit pip installieren**
   ```sh
   pip install doclayout-yolo
   ```

---

## 📥 Modell herunterladen

Laden Sie das vorab trainierte Modell herunter:
```sh
wget https://huggingface.co/juliozhao/DocLayout-YOLO-DocStructBench/resolve/main/doclayout_yolo_docstructbench_imgsz1024.pt -P models/
```

---

## 🚀 Vorhersagen durchführen

### 1. Nutzung mit Skript
```sh
python demo.py --model models/doclayout_yolo_docstructbench_imgsz1024.pt --image-path path/to/image
```

### 2. Nutzung mit Python SDK
```python
import cv2
from doclayout_yolo import YOLOv10

# Modell laden
model = YOLOv10("models/doclayout_yolo_docstructbench_imgsz1024.pt")

# Vorhersage durchführen
det_res = model.predict(
    "path/to/image",  # Pfad zum Bild
    imgsz=1024,       # Bildgröße für die Vorhersage
    conf=0.2,         # Konfidenzschwelle
    device="cuda:0"   # Gerät (z.B. 'cuda:0' oder 'cpu')
)

# Ergebnis annotieren und speichern
annotated_frame = det_res[0].plot(pil=True, line_width=5, font_size=20)
cv2.imwrite("result.jpg", annotated_frame)
```

---

## 📝 Beispielbilder
Beispielbilder zur Verwendung finden Sie im Verzeichnis `assets/example`.

---

## 🔍 Zusätzliche Ressourcen
Falls Sie PDF-Inhalte extrahieren möchten, nutzen Sie folgende Tools:
- [PDF-Extract-Kit](https://github.com/opendatalab/PDF-Extract-Kit)
- [MinerU](https://github.com/opendatalab/MinerU)

---

## 📌 Häufige Probleme & Lösungen
Falls etwas nicht funktioniert, prüfen Sie:
- Ist das Modell korrekt heruntergeladen? (`models/doclayout_yolo_docstructbench_imgsz1024.pt`)
- Wird die richtige Bildgröße (`imgsz`) verwendet?
- Läuft die Vorhersage auf der richtigen Hardware (`cuda` oder `cpu`)?

Weitere Details und Aktualisierungen finden Sie im offiziellen Repository: [DocLayout-YOLO](https://github.com/opendatalab/DocLayout-YOLO).

## TMPL::Integrate with your tools

- [ ] [Set up project integrations](https://jugit.fz-juelich.de/westai_acemate/docsynth/-/settings/integrations)

## Collaborate with your team

- [ ] [Invite team members and collaborators](https://docs.gitlab.com/ee/user/project/members/)
- [ ] [Create a new merge request](https://docs.gitlab.com/ee/user/project/merge_requests/creating_merge_requests.html)
- [ ] [Automatically close issues from merge requests](https://docs.gitlab.com/ee/user/project/issues/managing_issues.html#closing-issues-automatically)
- [ ] [Enable merge request approvals](https://docs.gitlab.com/ee/user/project/merge_requests/approvals/)
- [ ] [Set auto-merge](https://docs.gitlab.com/ee/user/project/merge_requests/merge_when_pipeline_succeeds.html)

## Test and Deploy

Use the built-in continuous integration in GitLab.

- [ ] [Get started with GitLab CI/CD](https://docs.gitlab.com/ee/ci/quick_start/index.html)
- [ ] [Analyze your code for known vulnerabilities with Static Application Security Testing (SAST)](https://docs.gitlab.com/ee/user/application_security/sast/)
- [ ] [Deploy to Kubernetes, Amazon EC2, or Amazon ECS using Auto Deploy](https://docs.gitlab.com/ee/topics/autodevops/requirements.html)
- [ ] [Use pull-based deployments for improved Kubernetes management](https://docs.gitlab.com/ee/user/clusters/agent/)
- [ ] [Set up protected environments](https://docs.gitlab.com/ee/ci/environments/protected_environments.html)

***
