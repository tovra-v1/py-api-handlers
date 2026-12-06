from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xxe-00/Handler00538', methods=['GET'])
	def Handler00538_get():
		return Handler00538_post()

	@app.route('/api/xxe-00/Handler00538', methods=['POST'])
	def Handler00538_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00538")
		
		if headers:
			param = headers[0]

		map79019 = {}
		map79019['keyA-79019'] = 'a-Value'
		map79019['keyB-79019'] = param
		map79019['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map79019['keyB-79019']
		bar = map79019['keyA-79019']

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

