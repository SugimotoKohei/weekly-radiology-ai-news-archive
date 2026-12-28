## 今週の Top Picks

### A multicenter deep learning framework integrating automated CT segmentation to predict prognosis and radiotherapy benefit in advanced esophageal squamous cell carcinoma. (PMID: [43242859](https://pubmed.ncbi.nlm.nih.gov/43242859/))
- 雑誌名: Translational oncology
- 公開日: 2026-12-26
- 著者名: Junfeng Zhao, Zongqian Yuan, Ying Li 他
- 所属: Department of Radiation Oncology, Shandong Cancer Hospital and Institute, Shandong First Medical University and Shandong Academy of Medical Sciences, Jinan, Shandong 250000, China; Department of Oncology, Cancer Center, West China Hospital, Sichuan University, Chengdu, Sichuan 610000, China 他
- タスク: 進行食道扁平上皮癌における予後予測および放射線治療ベネフィットの評価
- データ: 3施設から収集した治療前CT画像および臨床データ（計522名）
- 手法: Point-prompt補正付きVISTA3Dによる腫瘍セグメンテーションと、ResNet18ベースの深層学習モデルによる予後予測の統合フレームワーク
- 成果: 外部検証コホートでDice係数0.85、予後予測モデルのC-index 0.87を達成し、低リスク群で生存率が有意に良好であった
- 新規性: ポイントプロンプトを活用した自動セグメンテーションと深層学習モデルを組み合わせ、放射線治療の適応評価まで拡張した点
- 限界: 後方視的デザインであり、実臨床への導入にはさらなる前向き検証が必要

### Histology-trained, AI-based quantification of coronary plaque burden and composition on CTA validated against NIRS-IVUS. (PMID: [43242024](https://pubmed.ncbi.nlm.nih.gov/43242024/))
- 雑誌名: Journal of cardiovascular computed tomography
- 公開日: 2026-12-26
- 著者名: Ayşe Nur Özkaya İbiş, Anantharaman Ramasamy, Gönül Zeren 他
- 所属: Department of Cardiology, Barts Heart Center, St. Bartholomew's Hospital, London, UK; Department of Cardiology, Etlik City Hospital, Ankara, Turkey 他
- タスク: 冠動脈CTアンギオグラフィー（CTA）における冠動脈プラーク負荷と組成の定量評価
- データ: 慢性冠症候群患者39名（マッチングされた86セグメント、125病変）のCTAおよびNIRS-IVUS画像
- 手法: 組織学的参照基準に基づき訓練されたFDA承認済みのAIプラットフォーム（冠動脈CTフェノグラム生成）を用いたCTA解析とNIRS-IVUSとの比較
- 成果: 管腔や総アローマ体積等でNIRS-IVUSと強い相関を示し、壊死コア体積で脂質豊富病変をAUC 0.74〜0.80で識別した
- 新規性: 組織学的に訓練されたAIを用いたCTA解析結果を、モダリティ間 imaging（NIRS-IVUS）で直接検証した点
- 限界: 解析対象症例数が比較的少なく、大規模コホートでの確認が望まれる

### Predicting liver function decline after drug-eluting bead transarterial chemoembolization in patients with hepatocellular carcinoma using pretreatment magnetic resonance imaging and clinical features. (PMID: [43241438](https://pubmed.ncbi.nlm.nih.gov/43241438/))
- 雑誌名: Diagnostic and interventional radiology (Ankara, Turkey)
- 公開日: 2026-12-25
- 著者名: Nan Wei, Hanyi Zhang, Shengkai Zhao 他
- 所属: Heidelberg University Hospital, Department of Diagnostic and Interventional Radiology, Heidelberg, Germany; Liver Cancer Center Heidelberg, Heidelberg, Germany 他
- タスク: 肝細胞癌に対する薬剤溶出性ビーズ化学塞栓術（DEB-TACE）後の肝機能低下予測
- データ: ハイデルベルク大学病院で治療を受けた肝細胞癌患者189名（訓練群151名、テスト群38名）の二相性MRIおよび臨床データ
- 手法: MedicalNet由来の深層学習特徴量と、動脈相・門脈相MRIの自動セグメンテーションによる臓器体積を統合した「DualPhaseRegNet」の構築
- 成果: 高い特異度（Specificity）と陽性適中率（PPV）を示した一方で、感度は限定的であった
- 新規性: 治療前の二相性MRI特徴量と肝・脾体積、ALBIスコアを組み合わせたマルチモーダルなリスク予測フレームワークの提案
- 限界: 単施設の後方視的研究であり、感度が低いため単独のスクリーニングツールとしては不十分

### Ultra-low-dose photon-counting computed tomography enables comparable lung nodule detection as low-dose computed tomography for lung nodule follow-up. (PMID: [43236714](https://pubmed.ncbi.nlm.nih.gov/43236714/))
- 雑誌名: JTCVS open
- 公開日: 2026-12
- 著者名: Carolyn C Chang, Boyuan Li, Jason J Lee 他
- 所属: Department of Cardiothoracic Surgery, Stanford University School of Medicine, Stanford, Calif.; Department of Radiology, Stanford University School of Medicine, Stanford, Calif.
- タスク: 肺結節フォローアップにおける超低線量フォトンカウンティングCT（ULD-PCCT）を用いた結節検出
- データ: ペアでULD-PCCTおよび低線量CT（LDCT）を撮影した患者50名のデータ（臨床的に重要な結節116個）
- 手法: NVIDIAのMONAI深層学習アルゴリズムをLDCTとULD-PCCTの双方に適用し、検出性能を比較
- 成果: 標準的なLDCTと同等の検出感度（ULD-PCCTで96.6%、LDCTで97.4%）を、90%低い放射線線量で達成した
- 新規性: フォトンカウンティングCTによる超低線量撮影が、AI支援画像解析の互換性を損なわずに機能することを実証した点
- 限界: 単施設の前向き研究であり、専用の肺がんスクリーニング集団でのさらなる検証が必要

### Mavin: A 3D Mambavision Network for Brain Tumor Segmentation in MRI Images. (PMID: [43232996](https://pubmed.ncbi.nlm.nih.gov/43232996/))
- 雑誌名: Annual International Conference of the IEEE Engineering in Medicine and Biology Society. IEEE Engineering in Medicine and Biology Society. Annual International Conference
- 公開日: 2026-07
- 著者名: Harman Jani, Mehul S Raval, Kaumudi Joshipura
- 所属: 不明
- タスク: マルチモーダルMRI画像からの脳腫瘍セグメンテーション
- データ: Brain Tumor Segmentation Challenge 2025 データセット（6分割: 5分割交差検証、1分割テスト）
- 手法: 畳み込み特徴抽出、状態空間モデリング（Mamba）、およびトランスフォーマーベースのアテンションを階層型エンコーダ・デコーダに統合した「3D Mavin」モデル
- 成果: 検証セットおよびテストセットにおいて、Swin UNETRやnnU-Netなどの既存手法を上回るDiceスコア（WT: 0.930等）を達成
- 新規性: 3Dボリューム全体における長距離依存性の効率的なモデリングを目的として、MambaビジョンとU-Netを融合した新アーキテクチャの導入
- 限界: 組織学的多様性に対する頑健性の評価や、実臨床ワークフローへの統合検証が今後の課題

## 総括・編集後記


今週は、CTやMRIの高度なモダリティを活用したセグメンテーションや予後・リスク予測において、マルチモーダル統合や最新のTransformer・Mambaアーキテクチャを導入する研究が多数見られました。読者の皆様におかれは、まず自施設で運用可能なタスクを一つ選定し、公開コードや事前学習モデルを用いた小規模なPoCから評価を開始することをお勧めします。今後は、モデルの解釈性確保だけでなく、外部バリデーションやデータ不確実性（Uncertainty）の定量化に焦点を当てた検証視点がますます重要になるでしょう。
