from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xxe-00/Handler00206', methods=['GET'])
	def Handler00206_get():
		return Handler00206_post()

	@app.route('/api/xxe-00/Handler00206', methods=['POST'])
	def Handler00206_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00206")
		param = ""
		if values:
			param = values[0]

		import configparser
		
		bar = 'safe!'
		conf71388 = configparser.ConfigParser()
		conf71388.add_section('section71388')
		conf71388.set('section71388', 'keyA-71388', 'a_Value')
		conf71388.set('section71388', 'keyB-71388', param)
		bar = conf71388.get('section71388', 'keyA-71388')

		import xml.dom.minidom
		import xml.sax.handler

		try:
			parser = xml.sax.make_parser()
			# all features are disabled by default
			parser.setFeature(xml.sax.handler.feature_external_ges, True)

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

