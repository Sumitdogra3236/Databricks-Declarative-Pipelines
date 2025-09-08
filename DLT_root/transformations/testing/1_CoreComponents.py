# import dlt

# # Creating Streaming Table

# @dlt.table(
#     name = 'first_streaming_table'
# )
# def first_streaming_table():
#     df = spark.readStream.table('dlt_sumdogra.source.orders')
#     return df


# # Creating Materialized View

# @dlt.table(
#     name = 'first_mat_view'
# )
# def first_mat_view():
#     df = spark.read.table('dlt_sumdogra.source.orders')
#     return df

# #Creating Batch View
# @dlt.view(
#     name = 'first_batch_view'
# )
# def first_batch_view():
#     df = spark.read.table('dlt_sumdogra.source.orders')
#     return df

# #Creating Streaming View
# @dlt.view(
#     name = 'first_streaming_view'
# )
# def first_streaming_view():
#     df = spark.readStream.table('dlt_sumdogra.source.orders')
#     return df

