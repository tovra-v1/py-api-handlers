from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00281', methods=['GET'])
	def Handler00281_get():
		return Handler00281_post()

	@app.route('/api/xss-00/Handler00281', methods=['POST'])
	def Handler00281_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("Handler00281")
		if not param:
			param = ""

		bar = "This should never happen"
		if 'should' in bar:
			bar = param


		dict = {}
		dict['bar'] = bar
		dict['otherarg'] = 'this is it'
		RESPONSE += (
			'bar is \'{0[bar]}\' and otherarg is \'{0[otherarg]}\''.format(dict)
		)

		return RESPONSE

