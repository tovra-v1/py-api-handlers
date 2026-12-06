from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler00992', methods=['GET'])
	def Handler00992_get():
		return Handler00992_post()

	@app.route('/api/deserialization-00/Handler00992', methods=['POST'])
	def Handler00992_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00992" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00992"}\'."
		param = query_string[paramLoc + len("Handler00992") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		import html
		
		bar = html.escape(param)

		import pickle
		import base64
		import helpers.utils

		helpers.utils.sharedstr = "no pickles to be seen here"

		try:
			unpickled = pickle.loads(base64.urlsafe_b64decode(bar))
		except:
			RESPONSE += (
				'Unpickling failed!'
			)
			return RESPONSE

		RESPONSE += (
			f'shared string is {helpers.utils.sharedstr}'
		)

		return RESPONSE

