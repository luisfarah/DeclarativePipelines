# #CREATING STREAMING TABLE
# import dlt 

# @dlt.table(
#     name = "first_stream_table"
# )

# def first_stream_table():
#     df = spark.readStream.table("dlt.source.orders")
#     return df

# ##CREATE MATERIAL VIEW

# @dlt.table(
#     name = "first_mat_view"
# )
# def first_mat_view():

#     df = spark.read.table("dlt.source.orders")
#     return df


# ##CREATE BATCH VIEW

# @dlt.view(
#     name = "first_batch_view"
# )
# def first_batch_view():

#     df = spark.read.table("dlt.source.orders")
#     return df

# ##CREATE STREAMING VIEW
# @dlt.view(
#     name = "first_stream_view"
# )
# def first_stream_view():
#     df = spark.readStream.table("dlt.source.orders")
#     return df




