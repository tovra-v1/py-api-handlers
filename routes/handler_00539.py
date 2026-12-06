from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xxe-00/Handler00539', methods=['GET'])
	def Handler00539_get():
		return Handler00539_post()

	@app.route('/api/xxe-00/Handler00539', methods=['POST'])
	def Handler00539_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00539")
		
		if headers:
			param = headers[0]

		string25731 = 'help'
		string25731 += param
		string25731 += 'snapes on a plane'
		bar = string25731[4:-17]

		import xml.dom.minidom
		import xml.sax.handler

		try:
			parser = xml.sax.make_parser()
			# all features are disabled by default

			doc = xml.dom.minidom.parseString(bar, parser)

			out = ''
			processing = [doc.documentElement]
			while processing:
				e = processing.pop(0)
				if e.nodeType == xml.dom.Node.TEXT_NODE:
					out += e.data
				else:
					processing[:0] = e.childNodes

			RESPONSE += (
				f'Your XML doc results are: <br>{escape_for_html(out)}'
			)
		except:
			RESPONSE += (
				f'There was an error reading your XML doc:<br>{escape_for_html(bar)}'
			)

		return RESPONSE

