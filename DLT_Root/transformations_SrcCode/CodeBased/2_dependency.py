# ##CREATING END-TO -END BASIC PIPELINE
# import dlt
# from pyspark.sql.functions import *

# #Staging Area
# @dlt.table(
#     name = "staging_orders"
# )
# def staging_orders():
#     df = spark.readStream.table("dlt.source.orders")
#     return df 

# ##CREATING TRANSFORMED AREA
# @dlt.view(
#     name = "transformed_orders"
# )
# def transformed_orders():
#     df = spark.readStream.table("staging_orders")
#     df = df.withColumn("order_status", lower(col("order_status")))
#     return df

# ##CREATING AGGREGATED AREA
# @dlt.table(
#     name = "aggregated_orders"
# )
# def aggregated_orders():
    
#     df = spark.readStream.table("transformed_orders")
#     df = df.groupBy("order_status").count()
#     return df 