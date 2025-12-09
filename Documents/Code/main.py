import functions_framework
from google.cloud import bigquery

@functions_framework.http



def embargo_update(request):
    """HTTP Cloud Function.
    Args:
        request (flask.Request): The request object.
        <https://flask.palletsprojects.com/en/1.1.x/api/#incoming-request-data>
    Returns:
        The response text, or any set of values that can be turned into a
        Response object using `make_response`
        <https://flask.palletsprojects.com/en/1.1.x/api/#flask.make_response>.
    """
    client = bigquery.Client(project="asuka-sandbox-337402")
    request_json = request.get_json(silent=True)
    request_args = request.args

    if request_json and 'id' in request_json:
        id = request_json['id']
    elif request_args and 'id' in request_args:
        id = request_args['id']
    else:
        id = '0'
    
    QUERY = (
      f"""
      UPDATE
        `asuka-sandbox-337402.embargo.cymbal_smartmap`
      SET
        embargo_date =
          CASE
            WHEN embargo_date IS NULL THEN current_date()
            ELSE NULL
          END
      WHERE
        SA3_ID="{id}"
     """
    )
    query_job = client.query(QUERY)  # API request
    rows = query_job.result()  # Waits for query to finish


    return f"updated id:{id}"
