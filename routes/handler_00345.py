from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler00345', methods=['GET'])
	def Handler00345_get():
		return Handler00345_post()

	@app.route('/api/codeinj-00/Handler00345', methods=['POST'])
	def Handler00345_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("Handler00345")
		if not param:
			param = ""

		map7018 = {}
		map7018['keyA-7018'] = 'a-Value'
		map7018['keyB-7018'] = param
		map7018['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map7018['keyB-7018']
		bar = map7018['keyA-7018']

		if not bar.startswith('\'') or not bar.endswith('\'') or '\'' in bar[1:-1]:
			RESPONSE += (
				"Eval argument must be a plain string literal."
			)
			return RESPONSE		

		try:
			RESPONSE += (
				eval(bar)
			)
		except:
			RESPONSE += (
				f'Error evaluating expression \'{escape_for_html(bar)}\''
			)

		return RESPONSE

