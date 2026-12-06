from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00280', methods=['GET'])
	def Handler00280_get():
		return Handler00280_post()

	@app.route('/api/xss-00/Handler00280', methods=['POST'])
	def Handler00280_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("Handler00280")
		if not param:
			param = ""

		map40477 = {}
		map40477['keyA-40477'] = 'a-Value'
		map40477['keyB-40477'] = param
		map40477['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map40477['keyB-40477']
		bar = map40477['keyA-40477']


		dict = {}
		dict['bar'] = bar
		dict['otherarg'] = 'this is it'
		RESPONSE += (
			'bar is \'{0[bar]}\' and otherarg is \'{0[otherarg]}\''.format(dict)
		)

		return RESPONSE

