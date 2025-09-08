# # Creating an End-to-end Basic Pipeline
# import dlt
# from pyspark.sql.functions import *
# # Staging area
# @dlt.table(
#     name='staging_orders'
# )

# def staging_orders():
#     df = spark.readStream.table('dlt_sumdogra.source.orders')
#     df = df.withColumn('order_status', lower(col('order_status')))
#     return df

# #Creating Tranformed 

# @dlt.view(
#     name = 'transformed_orders'
# )
# def transformed_orders():
#     df = spark.readStream.table('staging_orders')
#     return df

# # Creating aggregated 
# @dlt.table(
#     name = 'aggregated_orders'
# )
# def aggregated_orders():
#     df = spark.readStream.table('transformed_orders')
#     df = df.groupBy('order_status').count()
#     return df



