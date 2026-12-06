from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler00156', methods=['GET'])
	def Handler00156_get():
		return Handler00156_post()

	@app.route('/api/codeinj-00/Handler00156', methods=['POST'])
	def Handler00156_post():
		RESPONSE = ""

		param = request.form.get("Handler00156")
		if not param:
			param = ""

		num = 86
		
		if 7 * 42 - num > 200:
			bar = 'This_should_always_happen'
		else:
			bar = param

		try:
			RESPONSE += (
				eval(bar)
			)
		except:
			RESPONSE += (
				f'Error evaluating expression \'{escape_for_html(bar)}\''
			)

		return RESPONSE

