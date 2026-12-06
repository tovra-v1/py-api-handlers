from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/trustbound-00/Handler00984', methods=['GET'])
	def Handler00984_get():
		return Handler00984_post()

	@app.route('/api/trustbound-00/Handler00984', methods=['POST'])
	def Handler00984_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00984" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00984"}\'."
		param = query_string[paramLoc + len("Handler00984") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		import helpers.utils
		bar = helpers.utils.escape_for_html(param)

		import flask

		flask.session['userid'] = bar

		RESPONSE += (
			f'Item: \'userid\' with value \'{escape_for_html(bar)}'
			'\'saved in session.'
		)

		return RESPONSE

