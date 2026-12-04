from api import app, db, models
from ariadne import (load_schema_from_path,
                     make_executable_schema,
                     graphql_sync,
                     ObjectType)
from ariadne.explorer import ExplorerPlayground
from flask import request, jsonify
from api.queries import resolve_posts, resolve_post

query = ObjectType("Query")
query.set_field("listPosts", resolve_posts)
query.set_field("getPost", resolve_post)

type_defs = load_schema_from_path("schema.graphql")

schema = make_executable_schema(
    type_defs, query
)

PLAYGROUND_HTML = ExplorerPlayground(title="Cool API").html(None)


@app.route("/graphql", methods=["GET"])
def graphql_playground():
    return PLAYGROUND_HTML, 200


@app.route("/graphql", methods=["POST"])
def graphql_server():
    data = request.get_json()
    success, result = graphql_sync(
        schema,
        data,
        context_value=request,
        debug=app.debug
    )

    status_code = 200 if success else 400
    return jsonify(result), status_code
