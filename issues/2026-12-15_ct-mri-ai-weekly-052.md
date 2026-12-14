## 今週の Top Picks

### Abstract Supplement: Biomarkers. (PMID: [43181014](https://pubmed.ncbi.nlm.nih.gov/43181014/))
- 雑誌名: Insights into imaging
- 公開日: 2026-12-13
- 著者名: Axide Haoni 他
- 所属: Department of Urology, Renji Hospital, Shanghai Jiao Tong University School of Medicine, Shanghai, China. 他
- タスク: 腎腫瘍の病理分類予測
- データ: 5施設の多機関データ（計1921例）
- 手法: マルチフェーズ造影CTと臨床検査値を統合するマルチモーダルAIモデル（AI-M2RAL）およびSeqFusionブロック
- 成果: 内部・外部テストコホートでマクロ平均AUC 0.942および0.920を達成し、非熟練医の診断精度を有意に向上
- 新規性: マルチフェーズ造影CTの網羅的なラジオミクス特徴量と臨床検査値をSeqFusionで統合した点
- 限界: 後方視的デザインによる検証であり、実際の臨床ワークフローへの組み込み評価が必要


### Abstract Supplement: Biomarkers. (PMID: [43181631](https://pubmed.ncbi.nlm.nih.gov/43181631/))
- 雑誌名: European radiology experimental
- 公開日: 2026-12-14
- 著者名: Ville Viertonen 他
- 所属: Department of Radiology, University of Turku and Turku University Hospital, Turku, Finland. 他
- タスク: 救急頸部MRIからの頸部膿瘍の自動検出
- データ: 単施設救急MRIデータベース（計316例）
- 手法: 弱教師ありスライス単位アノテーションを用いた軽量CNNによるマルチモーダルMRI入力構成の比較
- 成果: 3チャンネル融合（T1C, T2FS, ADC）により患者レベルAUC 0.905を達成し、個別シーケンスを有意に超越
- 新規性: 複数シーケンスの早期融合により、造影なしシーケンスでも高い検出性能が得られることを示した点
- 限界: 単施設データに基づく検証であり、異種スキャナー間での外因的妥当性の確認が必須

### Abstract Supplement: Biomarkers. (PMID: [43181334](https://pubmed.ncbi.nlm.nih.gov/43181334/))
- 雑誌名: Journal of cardiovascular magnetic resonance : official journal of the Society for Cardiovascular Magnetic Resonance
- 公開日: 2026-12-13
- 著者名: Halil Noyan 他
- 所属: Working Group on Cardiovascular Magnetic Resonance, Experimental and Clinical Research Center, a joint cooperation between the Charité - Universitätsmedizin Berlin and the Max-Delbrück-Center for Molecular Medicine, Berlin, Germany. 他
- タスク: 心臓血管磁気共鳴画像（CMR）による心外膜脂肪組織（EAT）の自動定量
- データ: 心血管疾患患者および健常者を含む165例の3D Dixon CMRケース
- 手法: 4つのDixon位相画像を入力としたno-new-U-Net（nnU-Net）による完全自動セグメンテーション
- 成果: 平均Dice係数0.896、容積一致率（r = 0.984）を達成し、処理時間を1分未満に短縮
- 新規性: アイソトロピック3D Dixon CMRから心室EATを高精度かつ高速に自動抽出するワークフローの確立
- 限界: 小規模な独立テストケースでの評価に留まっており、大規模コホートでの頑健性評価が必要

### Abstract Supplement: Biomarkers. (PMID: [43180407](https://pubmed.ncbi.nlm.nih.gov/43180407/))
- 雑誌名: European radiology
- 公開日: 2026-12-12
- 著者名: Jianxin Guo 他
- 所属: Key laboratory of Shaanxi Province for Craniofacial Precision Medicine Research, College of Stomatology, Xi'an Jiaotong University, Xi'an, China. 他
- タスク: 青少年における膝MRIを用いた骨成熟ステージングと年齢推定
- データ: 中国人患者1411例（開発・内部テスト）およびドイツ人患者100例（外部テスト）
- 手法: 2つのバックボーンと3つの入力戦略を組み合わせたマルチモーダルマルチタスクディープラーニングフレームワーク
- 成果: デュアルシーケンスResNetが最良の性能を示し、14歳および16歳の法的閾値判定で高いAUCを達成
- 新規性: ルーチンのサギタル膝MRIを活用し、ステージングと年齢回帰をマルチタスクで同時学習させた点
- 限界: 18歳の法的閾値判定における識別性能が十分ではなく、単独での法医学的判断には限界がある

### Abstract Supplement: Biomarkers. (PMID: [43182273](https://pubmed.ncbi.nlm.nih.gov/43182273/))
- 雑誌名: Neuroimage. Reports
- 公開日: 2027-03
- 著者名: Dhiego Souto Andrade 他
- 所属: Department of Neurology, Mayo Clinic, Phoenix, AZ, 85054, United States of America. 他
- タスク: 標準的3T MRIから7T様MRIを合成した頭痛サブタイプの分類
- データ: ペア構造を持つ3Tおよび7T MRI（67名）ならびに3T頭痛患者・健常者コホート（396名）
- 手法: 適応型敵対的生成ネットワーク（GAN）による7T様画像合成と3D CNNによる4クラス分類
- 成果: 合成7T画像を用いることで分類精度が37%から48%へ向上し、ROC分析で良好な識別能を示した
- 新規性: 臨床的に取得が困難な超高磁場7T MRIのコントラストと解剖学的詳細を標準3TからGANで再現した点
- 限界: 合成画像のアーティファクトが下流の診断タスクや説明可能性に与える影響のさらなる検証が必要

## 総括・編集後記

今週は、マルチモーダル統合やGANによる画質・コントラストの超解像・合成技術を活用し、診断精度や定量化の信頼性を高める研究が数多く見られました。読者の皆様におかれましては、まずは自施設の既存ワークフローに適用可能なセグメンテーションや合成モデルの小規模なPoC（概念実証）から評価を開始することをお勧めします。今後は、異種ベンダー間での外部バリデーションや、実運用時のバイアス、モデルの不確実性（Uncertainty）のモニタリング手法に注目していく視点が重要となります。
