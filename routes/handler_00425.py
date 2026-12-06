from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler00425', methods=['GET'])
	def Handler00425_get():
		return Handler00425_post()

	@app.route('/api/codeinj-00/Handler00425', methods=['POST'])
	def Handler00425_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00425" in request.form.getlist(name):
				param = name
				break

		string54686 = 'help'
		string54686 += param
		string54686 += 'snapes on a plane'
		bar = string54686[4:-17]

		try:
			exec(bar)
		except:
			RESPONSE += (
				f'Error executing statement \'{escape_for_html(bar)}\''
			)

		return RESPONSE

