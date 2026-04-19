## 文本分类实例
# step 1
from transformers import AutoTokenizer, AutoModelForSequenceClassification

# 加载数据
import pandas as pd
data = pd.read_csv("03/ChnSentiCorp_htl_all.csv")