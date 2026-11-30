## 今週の Top Picks

### Interpretable deep learning for three-stage focal liver lesion diagnosis on non-contrast MRI: a multicenter, prospective study. (PMID: [43108220](https://pubmed.ncbi.nlm.nih.gov/43108220/))
*   **雑誌名**: NPJ digital medicine
*   **公開日**: 2026-08-18
*   **著者名**: Shunjie Dong, Zhehan Shen, Ji Xia 他
*   **所属**: Department of Radiology & Faculty of Medical Imaging Technology, Ruijin Hospital, College of Health Science and Technology, Shanghai Jiao Tong University School of Medicine, Shanghai, China. 他
*   **タスク**: 非造影MRIを用いた肝限局性病変 (FLL) の自動検出、セグメンテーション、良悪性分類、悪性病変の4サブタイプ分類。
*   **データ**: 9施設から12,823患者の大規模多施設コホート（後向きデータと単施設前向きデータ）。
*   **手法**: PRISM (Plain MRI Recognition and Interpretable System for hepatic Malignancy) という3段階深層学習フレームワーク。
*   **成果**: 良悪性分類で平均精度0.981、4サブタイプ分類で0.859を達成。読影医支援により診断精度が4.4%〜12.1%向上し、読影時間は30.5%〜66.6%短縮。前向き研究では低リスク群の陰性予測値 (NPV) が99.1%と高かった。
*   **新規性**: 大規模多施設データと前向き研究で、非造影MRIのみから肝限局性病変の検出・分類・サブタイプ分類を可能にする3段階の解釈可能な深層学習フレームワークを提案し、診断精度向上と読影時間短縮を示した。
*   **限界**: なし

### A fully automated deep learning pipeline system for carotid plaque segmentation and vulnerability classification on multi-contrast MRI: a multicenter study. (PMID: [43099478](https://pubmed.ncbi.nlm.nih.gov/43099478/))
*   **雑誌名**: BMC medicine
*   **公開日**: 2026-09-02
*   **著者名**: Qun Gai, Yue Zhang, Jinxu Liu 他
*   **所属**: Department of Radiology and Nuclear Medicine, Xuanwu Hospital, Capital Medical University, Changchun Street, No. 45, Beijing, 100053, China. 他
*   **タスク**: 多コントラスト高分解能血管壁MRI (HR-VWI) を用いた頸動脈プラークの完全自動セグメンテーションと脆弱性分類。
*   **データ**: 4施設から1,315患者の1,610頸動脈（トレーニング、内部テスト、外部テスト、前向きテストセット）。
*   **手法**: CFAPS (carotid fully automated pipeline system) という深層学習パイプライン。
*   **成果**: セグメンテーションDice係数 (DSC) 0.855-0.863。脆弱性分類AUC 0.884-0.942。若手放射線科医よりも優れ、分析時間を71.63秒から0.53秒に短縮。AIリスク分類は脳卒中フリー生存率と有意に関連した。
*   **新規性**: 多施設データを用いて、多コントラストMRIからの頸動脈プラークの完全自動セグメンテーションと脆弱性分類、さらに脳卒中フリー生存率との関連まで示した汎用性の高い深層学習パイプラインを開発した。
*   **限界**: なし

### Lightweight non-contrast CT-based multimodal artificial intelligence for subtype classification of hepatic cystic echinococcosis in resource-limited clinical settings. (PMID: [43108276](https://pubmed.ncbi.nlm.nih.gov/43108276/))
*   **雑誌名**: NPJ digital medicine
*   **公開日**: 2026-08-17
*   **著者名**: Zhanjin Wang, Xuxia A, Weiwei Xue 他
*   **所属**: Qinghai University, Xining, Qinghai, China. 他
*   **タスク**: 非造影CTベースのマルチモーダルAIによる肝包虫症 (HCE) のWHO-IWGE CE1-CE5サブタイプ分類。
*   **データ**: 733患者（開発・内部バリデーション）、261患者（外部バリデーション）の多施設データ。
*   **手法**: 軽量で解釈可能な2段階マルチモーダル深層学習フレームワーク（2Dマルチスライス、3D体積、ラジオミクス特徴を統合）。
*   **成果**: マルチモーダルモデルが最高のmacro-AUC (内部0.942, 外部0.931) を達成。AI支援により医師のmacro-AUCが向上 (0.905→0.970, 0.902→0.963)。
*   **新規性**: リソースが限られた臨床環境向けに、非造影CTのみで肝包虫症のサブタイプ分類を可能にする軽量かつ解釈可能なマルチモーダルAIフレームワークを開発し、多施設外部バリデーションで医師の診断性能向上を示した。
*   **限界**: なし

### Automated Sacroiliac Joint Localization and Multilabel Classification of MRI Structural Lesions in Axial Spondyloarthritis: Multicenter External Validation and Radiologist Comparison. (PMID: [43103967](https://pubmed.ncbi.nlm.nih.gov/43103967/))
*   **雑誌名**: Academic radiology
*   **公開日**: 2026-11-27
*   **著者名**: Qinmei Yang, Zefeiyun Chen, Xiaqing Chen 他
*   **所属**: Department of Radiology, The Third Affiliated Hospital, Southern Medical University (Academy of Orthopedics), Guangzhou, China. 他
*   **タスク**: 軸性脊椎関節炎 (AxSpA) における仙腸関節 (SIJ) の自動局所化とMRI構造病変（びらん、硬化、強直）の多ラベル分類。
*   **データ**: 3施設から833患者の多施設後向きデータ。
*   **手法**: nnDetectionベースの3D検出器とResNet-50分類器を用いた深層学習パイプライン。
*   **成果**: 検出器はDice係数 >0.75, AUFROC/AP@0.5 >0.90。外部テストAUCはびらん0.807、硬化0.822、強直0.970。強直検出では若手放射線科医を上回り、ベテラン放射線科医と同等の性能を示した。
*   **新規性**: 多施設データを用いて、軸性脊椎関節炎における仙腸関節の自動局所化とMRI構造病変の多ラベル分類を行う解釈可能な深層学習パイプラインを開発し、多施設外部バリデーションと読影医比較でその有効性を示した。
*   **限界**: なし

### Contrast-Enhancing Tumor Margin Detection in Gliomas using Non-Contrast MRI: From Human-Only to Human-AI Assisted Assessment. (PMID: [43102582](https://pubmed.ncbi.nlm.nih.gov/43102582/))
*   **雑誌名**: Neuroradiology
*   **公開日**: 2026-11-27
*   **著者名**: Ivar J H G Wamelink, Aynur Azizova, Elif Kaya 他
*   **所属**: Department of Radiology and Nuclear Medicine, Amsterdam University Medical Centers, Amsterdam, Netherlands. 他
*   **タスク**: 非造影MRIを用いたグリオーマの造影増強腫瘍コア（マージン）検出とAI支援セグメンテーションの評価。
*   **データ**: BraTS (n=989) とUCSF-PDGM (n=501) データセットでモデルを訓練。117患者の膠芽腫非造影MRIデータで評価。
*   **手法**: 深層学習セグメンテーションモデルを訓練し、AI支援読影と人間のみの読影を比較。
*   **成果**: AI支援読影は人間のみの読影と比較してDice類似度を0.09向上 (0.82 vs 0.72)、Hausdorff距離を大幅に短縮、絶対体積誤差を10.3ml減少させた。
*   **新規性**: 大規模データで訓練されたAIモデルが、非造影MRIのみからグリオーマの造影増強腫瘍コアを高い精度でセグメンテーションできることを示し、AI支援が人間の読影性能を向上させる可能性を提示した。
*   **限界**: AI支援が人間のセグメンテーション精度に与える影響についてはさらなる調査が必要。

## 総括・編集後記

今週は、非造影CT/MRI画像からAIが診断支援を行う研究が目立ち、特に造影剤使用を減らすことで患者負担を軽減しつつ診断精度を維持・向上させる可能性が示されました。これらの技術は、肝病変、頸動脈プラーク、肝包虫症、仙腸関節病変、グリオーマなど多岐にわたり、多施設研究や外部バリデーションを通じてその汎用性と臨床的有用性が検証されつつあります。読者の皆様には、これらの非造影AIモデルが自施設のワークフローにどのように組み込めるか、あるいはPoC（概念実証）を通じてその効果を評価することを検討されることをお勧めします。
