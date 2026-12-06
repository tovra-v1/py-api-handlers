from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler00349', methods=['GET'])
	def Handler00349_get():
		return Handler00349_post()

	@app.route('/api/deserialization-00/Handler00349', methods=['POST'])
	def Handler00349_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("Handler00349")
		if not param:
			param = ""

		map69172 = {}
		map69172['keyA-69172'] = 'a-Value'
		map69172['keyB-69172'] = param
		map69172['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map69172['keyB-69172']
		bar = map69172['keyA-69172']

		import pickle
		import base64
		import helpers.utils

		helpers.utils.sharedstr = "no pickles to be seen here"

		try:
			unpickled = pickle.loads(base64.urlsafe_b64decode(bar))
		except:
			RESPONSE += (
				'Unpickling failed!'
			)
			return RESPONSE

		RESPONSE += (
			f'shared string is {helpers.utils.sharedstr}'
		)

		return RESPONSE

