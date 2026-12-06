from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/sqli-00/Handler00455', methods=['GET'])
	def Handler00455_get():
		return Handler00455_post()

	@app.route('/api/sqli-00/Handler00455', methods=['POST'])
	def Handler00455_post():
		RESPONSE = ""

		param = request.headers.get("Handler00455")
		if not param:
		    param = ""

		map61311 = {}
		map61311['keyA-61311'] = 'a-Value'
		map61311['keyB-61311'] = param
		map61311['keyC'] = 'another-Value'
		bar = map61311['keyB-61311']

		import helpers.db_sqlite

		sql = f'SELECT username from USERS where password = \'{bar}\''
		con = helpers.db_sqlite.get_connection()
		cur = con.cursor()
		cur.execute(sql)
		RESPONSE += (
			helpers.db_sqlite.results(cur, sql)
		)
		con.close()

		return RESPONSE

