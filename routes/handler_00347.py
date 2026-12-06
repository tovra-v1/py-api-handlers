from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler00347', methods=['GET'])
	def Handler00347_get():
		return Handler00347_post()

	@app.route('/api/codeinj-00/Handler00347', methods=['POST'])
	def Handler00347_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("Handler00347")
		if not param:
			param = ""

		map78565 = {}
		map78565['keyA-78565'] = 'a-Value'
		map78565['keyB-78565'] = param
		map78565['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map78565['keyB-78565']
		bar = map78565['keyA-78565']

		try:
			exec(bar)
		except:
			RESPONSE += (
				f'Error executing statement \'{escape_for_html(bar)}\''
			)

		return RESPONSE

