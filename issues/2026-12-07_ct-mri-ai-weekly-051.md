## 今週の Top Picks

### Automatic volumetric evaluation of cervical lymph nodes on contrast-enhanced CT
 using the nnU-Net framework in oral cancer patients. (PMID: [43146184](https://pubmed.ncbi.nlm.nih.gov/43146184/))
- 雑誌名: Quantitative imaging in medicine and surgery
- 公開日: 2026-12-01
- 著者名: Kento Odaka, Kei Kitamura, Akihiro Nishiyama 他
- 所属: Department of Oral and Maxillofacial Radiology, Tokyo Dental College, Tokyo, Japan. 他
- タスク: 口腔がん患者の造影CTにおける頸部リンパ節の自動セグメンテーションと体積評価
- データ: 20名の患者（術前・術後含む）の造影CTデータから手動描出された877個のリンパ節
- 手法: Python上のnnU-Net v2フレームワークを用いた5分割交差検証による自動セグメンテーションパイプライン
- 成果: 平均精度0.917、感度0.917、Dice係数0.916、ASSD 0.46 mmという高いセグメンテーション精度を達成
- 新規性: 従来の短径評価を超えた、定量的かつ網羅的な頸部リンパ節の自動体積評価基盤を構築した点
- 限界: 顔面動脈や顎下腺の一部を誤検出し、内頸静脈や特定の筋肉隣接部で検出漏れが生じる点

### A Lesion-Guided Deep Learning Pipeline for Automated Spinal SPARCC Scoring on MRI in Axial Spondyloarthritis: A Multicenter External Validation Study. (PMID: [43144927](https://pubmed.ncbi.nlm.nih.gov/43144927/))
- 雑誌名: Journal of magnetic resonance imaging : JMRI
- 公開日: 2026-12-06
- 著者名: Shengyao Wang, Yihui Zhang, Pengfei Liu 他
- 所属: Department of Radiology, The First Affiliated Hospital of Nanjing Medical University, Nanjing, China. 他
- タスク: 軸性脊椎関節炎におけるMRI脊椎骨髄浮腫の自動セグメンテーションとSPARCCスコアリング
- データ: 開発用260名（780セグメント）、外部テスト用248名（321セグメント）の多施設データ
- 手法: 2D nnU-NetとResNet-18/34を用いたセグメンテーション、分類、および領域別スコアリングの統合パイプライン
- 成果: 外部テストでDice係数0.79、AUROC 0.95を達成し、予測スコアの平均絶対誤差（MAE）は最大スコアの約3.7%と極めて良好な精度を示した
- 新規性: 異種プロトコルが混在する多施設外部検証において、病変ガイド付きの完全自動SPARCCスコアリングの頑健性を実証した点
- 限界: 後向き研究であり、さらなる前向き臨床試験による検証が必要な点

### Artificial intelligence for clinically significant prostate cancer detection: a modality-specific meta-analysis of MRI reader workflows and emerging ultrasound applications. (PMID: [43142433](https://pubmed.ncbi.nlm.nih.gov/43124233/>))
- 雑誌名: European radiology
- 公開日: 2026-12-05
- 著者名: Haowen Wu, Wei Zhang, Luchen Yang 他
- 所属: Department of Urology, Institute of Urology, West China Hospital of Sichuan University, Chengdu, China. 他
- タスク: 臨床的に有意な前立腺がん（csPCa）検出におけるMRIワークフローおよび超音波AIの性能評価
- データ: 26件の研究（MRI単独AI 13件、AI支援MRI 8件、超音波AI 5件、計6194患者）を用いたメタアナリシス
- 手法: 二変量ランダム効果モデルによるプールされた感度・特異度の算出およびAIと人間の絶対差の推定
- 成果: AI単体は専門医を上回らなかったが、経験の浅い読影者に対しては感度が6.2ポイント、特異度が8.4ポイント向上し、強力な支援ツールとなることを示した
- 新規性: モダリティ（MRI/超音波）と読影者の経験値を考慮したワークフロー別のAI有用性を体系的にメタアナリシスした点
- 限界: 超音波に関する研究数が少なく、ルーチン臨床導入にはさらなる検証が必要な点

### Deep learning-based automated multi-structure craniomaxillofacial segmentation for computer-aided orthognathic surgical simulation. (PMID: [43139735](https://pubmed.ncbi.nlm.nih.gov/43139735/))
- 雑誌名: International journal of oral and maxillofacial surgery
- 公開日: 2026-12-04
- 著者名: S Yang, D Kim, K Gu 他
- 所属: Department of Oral and Maxillofacial Surgery, Houston Methodist Research Institute, Houston, TX, USA. 他
- タスク: 顎矯正手術のコンピュータ支援シミュレーションに向けた頭蓋顎顔面（CMF）15構造物の自動セグメンテーション
- データ: 顎変形症患者の術前CT画像50例（訓練30、検証10、テスト10）
- 手法: 3D nnU-Netベースのモデルを用いた多クラスセグメンテーションフレームワーク
- 成果: 平均Dice係数0.9597、ASSD 0.2228 mmと高精度を達成し、1症例あたり120秒未満での処理を実現した
- 新規性: 術前シミュレーションに不可欠な15種類もの細かなCMF構造物を同時に、短時間かつ高精度に自動再構成できる点
- 限界: 予備的な小規模コホート研究であり、より多様な症例での検証が必要な点

### Deep learning based synthetic contrast-enhanced abdominal CT: clinical feasibility in oncologic and post-surgical/interventional patients. (PMID: [43130614](https://pubmed.ncbi.nlm.nih.gov/43130614/))
- 雑誌名: Abdominal radiology (New York)
- 公開日: 2026-12-03
- 著者名: Seungchul Han, Jong-Min Kim, Junghoan Park 他
- 所属: Department of Radiology, The University of Texas Southwestern Medical Center, Dallas, USA. 他
- タスク: 非造影CT（NECT）から深層学習ベースの合成造影CT（DL-SynCCT）を生成し、腫瘍病変および術後合併症の検出能を評価
- データ: 3施設から収集された腫瘍症例241例および術後/インターベンション症例59例のマルチベンダーCTデータ
- 手法: 既存アルゴリズムで生成したDL-SynCCTをNECTに追加し、3名の放射線科医による2読影セッションでの検出能と診断確信度を比較
- 成果: 腫瘍および術後合併症のプールされた感度がそれぞれ6.7%、6.0%向上し、全群で診断確信度が有意に向上した
- 新規性: 造影剤を使用せずに生成した合成造影CTの追加が、実際の読影における感度と確信度を臨床的に高めることをマルチベンダー・多施設で証明した点
- 限界: 後向きデザインであり、造影禁忌患者における実臨床での前向き評価がさらに求められる点

## 総括・編集後記

今週は、nnU-Netを基盤とした高精度なセグメンテーション技術が、頸部リンパ節や脊椎、頭蓋顎顔面などの多様な解剖学的領域で臨床応用へ直結する成果が目立ちました。読者の皆様におかれましては、自施設のエース級プロトコルやマルチベンダー環境を想定した外部バリデーション結果の確認から、段階的なPoC（概念実証）の検討を進めることをお勧めいたします。今後は、モデルの単なる診断精度だけでなく、実際のワークフローにおける読影者負荷の軽減や、外部データのバイアスが運用ログに与える影響のモニタリングに注視していく必要があります。
