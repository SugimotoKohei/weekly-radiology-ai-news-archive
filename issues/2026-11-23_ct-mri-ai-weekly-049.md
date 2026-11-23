## 今週の Top Picks

### Deep Learning Model Based on Automated CT Image Segmentation for Predicting Pathological Complete Response in Lung Cancer Patients Receiving Neoadjuvant Immunotherapy and Chemotherapy: A Multicenter Study. (PMID: [43068899](https://pubmed.ncbi.nlm.nih.gov/43068899/))
*   **雑誌名**: Advanced science
*   **公開日**: 2026-11-22
*   **著者名**: Junfeng Zhao, Weihao Gai, Mengjie Fang 他
*   **所属**: Department of Radiation Oncology, Shandong Cancer Hospital and Institute, Shandong First Medical University and Shandong Academy of Medical Sciences, Jinan, Shandong, China. 他
*   **タスク**: 術前免疫化学療法（NICT）を受けた非小細胞肺癌（NSCLC）患者の病理学的完全奏効（pCR）予測
*   **データ**: 3施設から収集された517名のNSCLC患者のCT画像
*   **手法**: VISTA3Dを用いたCT画像の自動腫瘍セグメンテーションに基づく深層学習モデルを構築。モデルで層別化された低リスク・高リスク患者間で腫瘍免疫微小環境を比較。
*   **成果**: モデルはコホートAでAUC 0.83、コホートCでAUC 0.81を達成し、Dice係数は0.83 ± 0.14。高リスク患者では術後補助免疫療法による生存率改善の可能性が示唆された（DFS HR: 0.55; OS HR: 0.51）。
*   **新規性**: インタラクティブ3Dセグメンテーションに基づく深層学習モデルをNICT後のNSCLC患者のpCR予測に適用し、多施設データで検証した点。
*   **限界**: 術後補助免疫療法による生存率改善の知見は、前向き検証が必要。

### AI-assisted reporting improves diagnostic concordance and reduces turnaround time in CT evaluation of rib fractures. (PMID: [43068144](https://pubmed.ncbi.nlm.nih.gov/43068144/))
*   **雑誌名**: American journal of translational research
*   **公開日**: 2026
*   **著者名**: Chun Xiong, Yiting Hu, Xinmeng Yu 他
*   **所属**: Department of Medical Imaging, Affiliated Hospital of Jinggangshan University Ji'an 343400, Jiangxi, China. 他
*   **タスク**: 肋骨骨折CT評価におけるAI支援レポート作成による診断一致度、骨折検出性能、レポート作成時間の改善
*   **データ**: 410件の胸部CT検査（専門家コンセンサスで肋骨骨折確認済み）
*   **手法**: 従来のレポート作成、AI単独評価、AI支援レポート作成の3グループを比較。上級放射線科医のコンセンサスを参照標準とした。
*   **成果**: AI支援レポートは、従来のレポート作成と比較して、患者あたりの平均骨折検出数が増加し（P = 0.029）、レポート作成時間が有意に短縮された（P < 0.001）。専門家コンセンサスとの一致度も向上し（完全一致率 84.6% vs 66.0%）、主要な不一致が減少した。
*   **新規性**: AI支援ワークフローが、従来の読影と比較して、肋骨骨折の診断一致度とレポート作成時間の両方を改善することを実証した点。
*   **限界**: 後ろ向き研究である。

### Predicting long-term tumor response to Gamma Knife radiosurgery in vestibular schwannoma: an integrated model of auto-segmentation, MRI radiomics, and dosimetric parameters. (PMID: [43068404](https://pubmed.ncbi.nlm.nih.gov/43068404/))
*   **雑誌名**: Journal of neuro-oncology
*   **公開日**: 2026-11-22
*   **著者名**: Chi-Jen Chou, Ting-Wei Chang, Huai-Che Yang 他
*   **所属**: Division of Neurosurgery, Department of Surgery, Kaohsiung Veterans General Hospital, Kaohsiung, Taiwan. 他
*   **タスク**: 聴神経腫瘍（VS）に対するガンマナイフ放射線手術（GKRS）後の長期腫瘍反応予測
*   **データ**: 155名のGKRS後長期フォローアップ患者の造影T1強調MRIデータ
*   **手法**: nnU-NetモデルによるVSの自動セグメンテーション。前治療MRIラジオミクス特徴量と臨床・線量関連変数を組み合わせた2段階機械学習フレームワーク（回帰 vs 非回帰、直接回帰 vs 遅延回帰）を構築。SHAP分析により重要な予測因子を特定。
*   **成果**: nnU-Netは外部テストデータセットで平均Dice係数91.16 ± 0.47%を達成。ステージ1（回帰 vs 非回帰）ではBalanced Random Forestが精度74.19 ± 7.21%、AUROC 72.43 ± 10.18%。ステージ2（直接回帰 vs 遅延回帰）ではSupport Vector Machineが精度64.05 ± 4.16%、AUROC 66.70 ± 6.21%。ラジオミクスと線量関連特徴量が重要な予測因子として特定された。
*   **新規性**: 深層学習による自動セグメンテーション、MRIラジオミクス、臨床変数、線量関連パラメータを統合し、VSのGKRS後長期反応を予測するフレームワークを開発した点。
*   **限界**: 予測精度はまだ改善の余地がある。

### AI-assisted longitudinal MRI assessment in multiple sclerosis: diagnostic performance and reduction in reporting time. (PMID: [43062681](https://pubmed.ncbi.nlm.nih.gov/43062681/))
*   **雑誌名**: Neuroradiology
*   **公開日**: 2026-11-20
*   **著者名**: Edoardo Masiello, Giorgio Maria Agazzi, Alberto Diena 他
*   **所属**: Neuroradiology Department, IRCCS Ospedale San Raffaele, Milan, Italy. 他
*   **タスク**: 多発性硬化症（MS）の縦断的MRI評価におけるAIプラットフォームの診断性能とレポート時間への影響
*   **データ**: 59名の再発寛解型MS患者のベースラインおよびフォローアップ脳MRI（3D FLAIRシーケンス）
*   **手法**: 経験の異なる2名の神経放射線科医がAI出力に盲検で評価。AI単独、読影医単独、AI支援読影医の性能を比較。参照標準はAI盲検コンセンサス。
*   **成果**: AI支援により、経験豊富な読影医の精度は88.1%から94.9%へ、経験の浅い読影医の精度は83.1%から89.8%へ向上した。両読影医の読影時間が有意に短縮された（中央値 0.9分および1.0分短縮、p < 0.001）。
*   **新規性**: 経験レベルにかかわらず、AI支援がMSの縦断的MRI評価における読影医の診断性能を向上させ、読影時間を短縮することを実証した点。
*   **限界**: 後ろ向き研究であり、単一施設での評価である。

### Leveraging AI for selective use of gadolinium contrast in brain MR. (PMID: [43052492](https://pubmed.ncbi.nlm.nih.gov/43052492/))
*   **雑誌名**: Communications medicine
*   **公開日**: 2026-07-30
*   **著者名**: Silvia Ingala, Marko Bauer, Ivar I J H G Wamelink 他
*   **所属**: Department of Radiology, Copenhagen University Hospital Rigshospitalet, Copenhagen, Denmark. 他
*   **タスク**: 脳MRIにおけるガドリニウム造影剤の選択的利用を最適化するリアルタイムAIアルゴリズムの開発と評価
*   **データ**: 2施設から収集された1251件の成人脳MRI検査。初回脳評価コホートとグリオーマモニタリングコホート。
*   **手法**: Apollo SmartGADというAIアルゴリズムが、スキャン中に取得された画像を分析し、非造影、減量造影、標準量造影のいずれかのプロトコルを推奨。
*   **成果**: 初回脳評価コホートでは、造影剤不要な検査を感度73%、特異度79%、陰性予測値86%で識別。グリオーマモニタリングコホートでは、全体感度77%、特異度78%でプロトコルを区別した。
*   **新規性**: ワークフローに統合されたリアルタイムAIが、脳MRIにおける造影剤投与の意思決定を支援し、不要な造影剤使用を削減できる可能性を示した点。
*   **限界**: 後ろ向き研究である。

## 総括・編集後記

今週は、CT/MRIを用いたAIによる診断支援、治療効果予測、ワークフロー効率化に関する論文が多数発表されました。特に、AI支援によるレポート作成時間の短縮や診断性能の向上、造影剤使用の最適化といった臨床応用が期待される分野は、PoC（概念実証）やパイロット導入を検討する価値があるでしょう。ただし、これらのAIモデルの多くは単一施設での検証に留まっており、多施設での外部バリデーションや、実際の臨床現場での長期的な運用ログに基づく効果検証が不可欠です。
