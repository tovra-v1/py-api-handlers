from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00082', methods=['GET'])
	def Handler00082_get():
		return Handler00082_post()

	@app.route('/api/xss-00/Handler00082', methods=['POST'])
	def Handler00082_post():
		RESPONSE = ""

		param = request.form.get("Handler00082")
		if not param:
			param = ""

		map15517 = {}
		map15517['keyA-15517'] = 'a-Value'
		map15517['keyB-15517'] = param
		map15517['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map15517['keyB-15517']
		bar = map15517['keyA-15517']


		RESPONSE += (
			f'Parameter value: {bar}'
		)

		return RESPONSE

