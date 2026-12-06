from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/sqli-00/Handler01203', methods=['GET'])
	def Handler01203_get():
		return Handler01203_post()

	@app.route('/api/sqli-00/Handler01203', methods=['POST'])
	def Handler01203_post():
		RESPONSE = ""

		param = request.args.get("Handler01203")
		if not param:
			param = ""


		import helpers.db_sqlite

		sql = f'SELECT username from USERS where password = ?'
		con = helpers.db_sqlite.get_connection()
		cur = con.cursor()
		cur.execute(sql, (param,))
		RESPONSE += (
			helpers.db_sqlite.results(cur, sql)
		)
		con.close()

		return RESPONSE


