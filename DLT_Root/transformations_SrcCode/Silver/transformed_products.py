import dlt
from pyspark.sql.functions import *
from pyspark.sql.types import *

#TRANSFORMING PRODUCT DATA
@dlt.view(
    name = "product_enr_view"
) 
def sales_stg_trns():
    df = spark.readStream.table("products_stg")
    df = df.withColumn("price", col("price").cast(IntegerType()))
    return df


##CREATING DESTINATION SILVER TBL
dlt.create_streaming_table(
    name = "products_enr"
)

dlt.create_auto_cdc_flow(
  target = "products_enr",
  source = "product_enr_view",
  keys = ["product_id"],
  sequence_by = col("last_updated"),
  stored_as_scd_type = 1
)