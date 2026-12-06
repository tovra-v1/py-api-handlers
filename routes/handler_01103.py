from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-01/Handler01103', methods=['GET'])
	def Handler01103_get():
		return Handler01103_post()

	@app.route('/api/xss-01/Handler01103', methods=['POST'])
	def Handler01103_post():
		RESPONSE = ""

		import helpers.separate_request
		scr = helpers.separate_request.request_wrapper(request)
		param = scr.get_safe_value("Handler01103")

		map63777 = {}
		map63777['keyA-63777'] = 'a-Value'
		map63777['keyB-63777'] = param
		map63777['keyC'] = 'another-Value'
		bar = map63777['keyB-63777']


		RESPONSE += (
			f'Parameter value: {bar}'
		)

		return RESPONSE

