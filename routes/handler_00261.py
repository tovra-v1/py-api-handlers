from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/trustbound-00/Handler00261', methods=['GET'])
	def Handler00261_get():
		return Handler00261_post()

	@app.route('/api/trustbound-00/Handler00261', methods=['POST'])
	def Handler00261_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00261")
		param = ""
		if values:
			param = values[0]

		map14820 = {}
		map14820['keyA-14820'] = 'a-Value'
		map14820['keyB-14820'] = param
		map14820['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map14820['keyB-14820']
		bar = map14820['keyA-14820']

		import flask

		flask.session[bar] = '12345'

		RESPONSE += (
			f'Item: \'{escape_for_html(bar)}'
			'\' with value: 12345 saved in session.'
		)

		return RESPONSE

