from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/trustbound-00/Handler00501', methods=['GET'])
	def Handler00501_get():
		return Handler00501_post()

	@app.route('/api/trustbound-00/Handler00501', methods=['POST'])
	def Handler00501_post():
		RESPONSE = ""

		param = request.headers.get("Handler00501")
		if not param:
		    param = ""

		map37779 = {}
		map37779['keyA-37779'] = 'a-Value'
		map37779['keyB-37779'] = param
		map37779['keyC'] = 'another-Value'
		bar = map37779['keyB-37779']

		import flask

		flask.session[bar] = '12345'

		RESPONSE += (
			f'Item: \'{escape_for_html(bar)}'
			'\' with value: 12345 saved in session.'
		)

		return RESPONSE

