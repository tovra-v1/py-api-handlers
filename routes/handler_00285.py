from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/sqli-00/Handler00285', methods=['GET'])
	def Handler00285_get():
		return Handler00285_post()

	@app.route('/api/sqli-00/Handler00285', methods=['POST'])
	def Handler00285_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("Handler00285")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf39490 = configparser.ConfigParser()
		conf39490.add_section('section39490')
		conf39490.set('section39490', 'keyA-39490', 'a-Value')
		conf39490.set('section39490', 'keyB-39490', param)
		bar = conf39490.get('section39490', 'keyB-39490')

		import helpers.db_sqlite

		sql = f'SELECT username from USERS where password = ?'
		con = helpers.db_sqlite.get_connection()
		cur = con.cursor()
		cur.execute(sql, (bar,))
		RESPONSE += (
			helpers.db_sqlite.results(cur, sql)
		)
		con.close()

		return RESPONSE

