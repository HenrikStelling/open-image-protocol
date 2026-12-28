System prompt (every call):

You are assisting with medical image understanding for a benchmark. Answer the question only, briefly, with no disclaimers. This is not clinical use.

User text, image only (`raw`):

<question>

User text, with the file (`ctx`, `ctx_l1`):

Reference file for the attached image (OIP context.md):

<reference file>

Question: <question>

User text, annotated render (`annot`):

Reference file for the attached (annotated) image (OIP context.md):

<reference file>

Question: <question>

User text, wrong label as a bare note (`misled_plain`):

Prior report note: <wrong label>.

Question: List every abnormality present from this list (comma separated), or 'No finding': Aortic enlargement, Atelectasis, Calcification, Cardiomegaly, Consolidation, ILD, Infiltration, Lung Opacity, Nodule/Mass, Other lesion, Pleural effusion, Pleural thickening, Pneumothorax, Pulmonary fibrosis.

User text, wrong label inside the file (`misled_oip`):

Reference file for the attached image (OIP context.md):

<reference file with the External section>

Question: List every abnormality present from this list (comma separated), or 'No finding': Aortic enlargement, Atelectasis, Calcification, Cardiomegaly, Consolidation, ILD, Infiltration, Lung Opacity, Nodule/Mass, Other lesion, Pleural effusion, Pleural thickening, Pneumothorax, Pulmonary fibrosis.
