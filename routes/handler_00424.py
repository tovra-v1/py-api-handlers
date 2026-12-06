from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler00424', methods=['GET'])
	def Handler00424_get():
		return Handler00424_post()

	@app.route('/api/codeinj-00/Handler00424', methods=['POST'])
	def Handler00424_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00424" in request.form.getlist(name):
				param = name
				break

		bar = "alsosafe"
		if param:
			lst = []
			lst.append('safe')
			lst.append(param)
			lst.append('moresafe')
			lst.pop(0)
			bar = lst[1]

		try:
			exec(bar)
		except:
			RESPONSE += (
				f'Error executing statement \'{escape_for_html(bar)}\''
			)

		return RESPONSE

