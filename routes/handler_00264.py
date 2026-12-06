from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler00264', methods=['GET'])
	def Handler00264_get():
		return Handler00264_post()

	@app.route('/api/codeinj-00/Handler00264', methods=['POST'])
	def Handler00264_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00264")
		param = ""
		if values:
			param = values[0]

		num = 86
		
		if 7 * 42 - num > 200:
			bar = 'This_should_always_happen'
		else:
			bar = param

		try:
			exec(bar)
		except:
			RESPONSE += (
				f'Error executing statement \'{escape_for_html(bar)}\''
			)

		return RESPONSE

