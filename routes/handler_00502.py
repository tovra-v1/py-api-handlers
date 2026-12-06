from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/trustbound-00/Handler00502', methods=['GET'])
	def Handler00502_get():
		return Handler00502_post()

	@app.route('/api/trustbound-00/Handler00502', methods=['POST'])
	def Handler00502_post():
		RESPONSE = ""

		param = request.headers.get("Handler00502")
		if not param:
		    param = ""

		bar = param + '_SafeStuff'

		import flask

		flask.session[bar] = '12345'

		RESPONSE += (
			f'Item: \'{escape_for_html(bar)}'
			'\' with value: 12345 saved in session.'
		)

		return RESPONSE

