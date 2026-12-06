from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00279', methods=['GET'])
	def Handler00279_get():
		return Handler00279_post()

	@app.route('/api/xss-00/Handler00279', methods=['POST'])
	def Handler00279_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("Handler00279")
		if not param:
			param = ""

		string59781 = ''
		data12 = ''
		copy = string59781
		string59781 = ''
		string59781 += param
		copy += 'SomeOKString'
		bar = copy


		otherarg = "static text"
		RESPONSE += (
			'bar is \'{0}\' and otherarg is \'{1}\''.format(bar, otherarg)
		)

		return RESPONSE

