""""""

from inline_snapshot import external, register_format_alias, snapshot

register_format_alias(".html", ".txt")

signature_show = snapshot(
    {
        (("identifier", "module_function"), ("show_signature", True)): external(
            "da2df1c0e3d9*.html"
        ),
        (("identifier", "module_function"), ("show_signature", False)): external(
            "d3f96b8d107b*.html"
        ),
        (("identifier", "moduleClass"), ("show_signature", True)): external(
            "hash:3434c6fccaee*.html"
        ),
        (("identifier", "moduleClass"), ("show_signature", False)): external(
            "hash:04925297663f*.html"
        ),
        (("identifier", "classFolder"), ("show_signature", True)): external(
            "hash:9bdbcd111c2c*.html"
        ),
        (("identifier", "classFolder"), ("show_signature", False)): external(
            "hash:92b0fb53d670*.html"
        ),
    }
)

inheritance = snapshot(
    {
        (("show_bases", False),): external("hash:a5f701c36905*.html"),
        (("show_bases", True),): external("hash:cbe9535ddb87*.html"),
    }
)

headings = snapshot(
    {
        (("argument_headings", True), ("heading_level", 1)): external("hash:61dc29181a62*.html"),
        (("argument_headings", True), ("heading_level", 2)): external("hash:2947fe8a21db*.html"),
        (("argument_headings", False), ("heading_level", 1)): external("hash:c3f4d95bee25*.html"),
        (("argument_headings", False), ("heading_level", 2)): external("hash:4fc866308f8b*.html"),
    }
)

headings_root = snapshot(
    {
        (
            ("show_root_full_path", True),
            ("show_root_heading", True),
            ("show_root_members_full_path", True),
        ): external("hash:fbdb38ecf7b1*.html"),
        (
            ("show_root_full_path", True),
            ("show_root_heading", False),
            ("show_root_members_full_path", True),
        ): external("uuid:6ce45521-d390-42e3-96e8-44f5b7bbfec2.html"),
        (
            ("show_root_full_path", False),
            ("show_root_heading", True),
            ("show_root_members_full_path", True),
        ): external("uuid:a3e41621-ad9d-4e37-85c4-797f8d700df4.html"),
        (
            ("show_root_full_path", False),
            ("show_root_heading", False),
            ("show_root_members_full_path", True),
        ): external("uuid:88fe1e77-044e-434d-8ae0-db762679d09d.html"),
        (
            ("show_root_full_path", True),
            ("show_root_heading", True),
            ("show_root_members_full_path", False),
        ): external("uuid:4a320e96-2c72-493d-b732-3d61fdd17147.html"),
        (
            ("show_root_full_path", True),
            ("show_root_heading", False),
            ("show_root_members_full_path", False),
        ): external("uuid:b565ba9c-dfec-4dcc-b63c-7d04013c8408.html"),
        (
            ("show_root_full_path", False),
            ("show_root_heading", True),
            ("show_root_members_full_path", False),
        ): external("uuid:0e1d2560-893a-43bc-9e57-8ec5ea06dea6.html"),
        (
            ("show_root_full_path", False),
            ("show_root_heading", False),
            ("show_root_members_full_path", False),
        ): external("uuid:278459f0-9945-4aca-a1c1-79b9f60d29f4.html"),
    }
)

headings_namespace = snapshot(
    {
        (
            ("show_category_heading", True),
            ("show_object_full_path", False),
            ("show_symbol_type_heading", False),
        ): external("hash:2cb6f36cfecd*.html"),
        (
            ("show_category_heading", True),
            ("show_object_full_path", True),
            ("show_symbol_type_heading", False),
        ): external("hash:b3137443bca9*.html"),
        (
            ("show_category_heading", False),
            ("show_object_full_path", True),
            ("show_symbol_type_heading", True),
        ): external("hash:15e3200b589c*.html"),
        (
            ("show_category_heading", False),
            ("show_object_full_path", False),
            ("show_symbol_type_heading", False),
        ): external("hash:cf1a3f1181ca*.html"),
        (
            ("show_category_heading", False),
            ("show_object_full_path", False),
            ("show_symbol_type_heading", True),
        ): external("hash:b8a649a0b654*.html"),
        (
            ("show_category_heading", True),
            ("show_object_full_path", False),
            ("show_symbol_type_heading", True),
        ): external("hash:e6cbaad043a2*.html"),
        (
            ("show_category_heading", True),
            ("show_object_full_path", True),
            ("show_symbol_type_heading", True),
        ): external("hash:902d6ee72136*.html"),
        (
            ("show_category_heading", False),
            ("show_object_full_path", True),
            ("show_symbol_type_heading", False),
        ): external("hash:7a2d79298680*.html"),
    }
)

toc = snapshot(
    {
        (("show_root_toc_entry", False), ("show_symbol_type_toc", True)): external(
            "hash:af053b6bd781*.html"
        ),
        (("show_root_toc_entry", False), ("show_symbol_type_toc", False)): external(
            "hash:083fb833203d*.html"
        ),
        (("show_root_toc_entry", True), ("show_symbol_type_toc", False)): external(
            "hash:29dee39262b6*.html"
        ),
        (("show_root_toc_entry", True), ("show_symbol_type_toc", True)): external(
            "hash:159377fdabea*.html"
        ),
    }
)

members = snapshot(
    {
        (("filters", False), ("members", False), ("members_order", "source")): external(
            "hash:8aeecc7e575c*.html"
        ),
        (("filters", False), ("members", False), ("members_order", "alphabetical")): external(
            "hash:6fe7ef6969cc*.html"
        ),
        (
            ("filters", ("!method1",)),
            ("members", False),
            ("members_order", "alphabetical"),
        ): external("hash:b360046d413f*.html"),
        (("filters", ("!method1",)), ("members", False), ("members_order", "source")): external(
            "hash:abc017eefa9d*.html"
        ),
        (
            ("filters", ("method*",)),
            ("members", False),
            ("members_order", "alphabetical"),
        ): external("hash:bcbbdfbe7a0f*.html"),
        (("filters", ("method*",)), ("members", False), ("members_order", "source")): external(
            "hash:b42f328b72ea*.html"
        ),
        (
            ("filters", ("!method1",)),
            ("members", ("method1",)),
            ("members_order", "alphabetical"),
        ): external("hash:bc5594bd8f7c*.html"),
        (
            ("filters", ("!method1",)),
            ("members", ("method1",)),
            ("members_order", "source"),
        ): external("hash:c0f8336de596*.html"),
        (
            ("filters", ("!method1",)),
            ("members", True),
            ("members_order", "alphabetical"),
        ): external("hash:62b9d830d640*.html"),
        (("filters", ("!method1",)), ("members", True), ("members_order", "source")): external(
            "hash:3430fb1eba91*.html"
        ),
        (
            ("filters", ("method*",)),
            ("members", ("method1",)),
            ("members_order", "alphabetical"),
        ): external("hash:80a90ec70912*.html"),
        (
            ("filters", ("method*",)),
            ("members", ("method1",)),
            ("members_order", "source"),
        ): external("hash:2b014ab43c87*.html"),
        (("filters", ("method*",)), ("members", True), ("members_order", "alphabetical")): external(
            "hash:11cb8fbdb160*.html"
        ),
        (("filters", ("method*",)), ("members", True), ("members_order", "source")): external(
            "hash:4ef04d6f6e4d*.html"
        ),
        (
            ("filters", False),
            ("members", ("method1",)),
            ("members_order", "alphabetical"),
        ): external("hash:510cec1edd58*.html"),
        (("filters", False), ("members", ("method1",)), ("members_order", "source")): external(
            "hash:01ca7e807eab*.html"
        ),
        (("filters", False), ("members", True), ("members_order", "alphabetical")): external(
            "hash:fe0f839f594b*.html"
        ),
        (("filters", False), ("members", True), ("members_order", "source")): external(
            "hash:9f4fc103a202*.html"
        ),
    }
)

members_namespace = snapshot(
    {
        (
            ("group_by_category", True),
            ("hidden_members", True),
            ("show_subnamespaces", False),
        ): external("hash:93031b69f537*.html"),
        (
            ("group_by_category", False),
            ("hidden_members", False),
            ("show_subnamespaces", False),
        ): external("hash:2be6e2739d8d*.html"),
        (
            ("group_by_category", True),
            ("hidden_members", True),
            ("show_subnamespaces", True),
        ): external("hash:9ee768f85eab*.html"),
        (
            ("group_by_category", False),
            ("hidden_members", False),
            ("show_subnamespaces", True),
        ): external("hash:81306c9d9550*.html"),
        (
            ("group_by_category", True),
            ("hidden_members", False),
            ("show_subnamespaces", True),
        ): external("hash:cd717d1020d4*.html"),
        (
            ("group_by_category", False),
            ("hidden_members", True),
            ("show_subnamespaces", False),
        ): external("hash:0d03d2fd7958*.html"),
        (
            ("group_by_category", True),
            ("hidden_members", False),
            ("show_subnamespaces", False),
        ): external("hash:a43048052005*.html"),
        (
            ("group_by_category", False),
            ("hidden_members", True),
            ("show_subnamespaces", True),
        ): external("hash:54d97c82cd98*.html"),
    }
)

members_summary = snapshot(
    {
        False: external("hash:73f9d2b8adc9*.html"),
        (
            ("classes", True),
            ("functions", True),
            ("namespaces", True),
            ("properties", True),
        ): external("hash:4d21c060520b*.html"),
        (
            ("classes", False),
            ("functions", True),
            ("namespaces", True),
            ("properties", False),
        ): external("hash:6225737a62d7*.html"),
        (
            ("classes", True),
            ("functions", False),
            ("namespaces", False),
            ("properties", True),
        ): external("hash:1e0705cd6b2a*.html"),
        True: external("hash:0113373833f7*.html"),
    }
)

members_class = snapshot(
    {
        (
            ("hidden_members", False),
            ("inherited_members", False),
            ("private_members", False),
            ("show_attributes", False),
        ): external("hash:c0ae6a7671e5*.html"),
        (
            ("hidden_members", False),
            ("inherited_members", True),
            ("private_members", False),
            ("show_attributes", True),
        ): external("hash:633e41a8caa2*.html"),
        (
            ("hidden_members", True),
            ("inherited_members", True),
            ("private_members", False),
            ("show_attributes", False),
        ): external("hash:8d1abcfa9673*.html"),
        (
            ("hidden_members", True),
            ("inherited_members", False),
            ("private_members", True),
            ("show_attributes", True),
        ): external("hash:4d5054c239ff*.html"),
        (
            ("hidden_members", False),
            ("inherited_members", True),
            ("private_members", True),
            ("show_attributes", False),
        ): external("hash:72f5e32ed616*.html"),
        (
            ("hidden_members", True),
            ("inherited_members", False),
            ("private_members", False),
            ("show_attributes", True),
        ): external("hash:e8623c8c5379*.html"),
        (
            ("hidden_members", False),
            ("inherited_members", False),
            ("private_members", True),
            ("show_attributes", True),
        ): external("hash:3064eb7990c8*.html"),
        (
            ("hidden_members", False),
            ("inherited_members", False),
            ("private_members", True),
            ("show_attributes", False),
        ): external("hash:b54a79de807d*.html"),
        (
            ("hidden_members", True),
            ("inherited_members", True),
            ("private_members", True),
            ("show_attributes", True),
        ): external("hash:a9269aa09aff*.html"),
        (
            ("hidden_members", False),
            ("inherited_members", False),
            ("private_members", False),
            ("show_attributes", True),
        ): external("hash:c18d13dabe5b*.html"),
        (
            ("hidden_members", True),
            ("inherited_members", True),
            ("private_members", True),
            ("show_attributes", False),
        ): external("hash:d733a8f7684b*.html"),
        (
            ("hidden_members", False),
            ("inherited_members", True),
            ("private_members", True),
            ("show_attributes", True),
        ): external("hash:18dbd9d10217*.html"),
        (
            ("hidden_members", True),
            ("inherited_members", False),
            ("private_members", True),
            ("show_attributes", False),
        ): external("hash:870cf8e9c6d0*.html"),
        (
            ("hidden_members", True),
            ("inherited_members", True),
            ("private_members", False),
            ("show_attributes", True),
        ): external("hash:b5d7db338d3c*.html"),
        (
            ("hidden_members", False),
            ("inherited_members", True),
            ("private_members", False),
            ("show_attributes", False),
        ): external("hash:6860ad9a23c1*.html"),
        (
            ("hidden_members", True),
            ("inherited_members", False),
            ("private_members", False),
            ("show_attributes", False),
        ): external("hash:62d3c2485e6c*.html"),
    }
)

no_docstring = snapshot(
    {
        (("show_if_no_docstring", True),): external("hash:7a881f20f14c*.html"),
        (("show_if_no_docstring", False),): external("hash:2bf2b59832bb*.html"),
    }
)
docstring_arguments = snapshot(
    {
        (
            ("docstring_section_style", "table"),
            ("parse_arguments", True),
            ("show_docstring_examples", True),
        ): external("hash:cb1da721afb0*.html"),
        (
            ("docstring_section_style", "table"),
            ("parse_arguments", False),
            ("show_docstring_examples", True),
        ): external("hash:782480b1cd02*.html"),
        (
            ("docstring_section_style", "table"),
            ("parse_arguments", True),
            ("show_docstring_examples", False),
        ): external("hash:75cc9eca631b*.html"),
        (
            ("docstring_section_style", "table"),
            ("parse_arguments", False),
            ("show_docstring_examples", False),
        ): external("hash:2bb13d44f2d2*.html"),
        (
            ("docstring_section_style", "list"),
            ("parse_arguments", True),
            ("show_docstring_examples", True),
        ): external("hash:1c56163e3277*.html"),
        (
            ("docstring_section_style", "list"),
            ("parse_arguments", False),
            ("show_docstring_examples", True),
        ): external("hash:bdcd35201ca8*.html"),
        (
            ("docstring_section_style", "list"),
            ("parse_arguments", True),
            ("show_docstring_examples", False),
        ): external("hash:c7ed3284d629*.html"),
        (
            ("docstring_section_style", "list"),
            ("parse_arguments", False),
            ("show_docstring_examples", False),
        ): external("hash:72504518c532*.html"),
        (
            ("docstring_section_style", "spacy"),
            ("parse_arguments", True),
            ("show_docstring_examples", True),
        ): external("hash:5bf0468411d2*.html"),
        (
            ("docstring_section_style", "spacy"),
            ("parse_arguments", False),
            ("show_docstring_examples", True),
        ): external("hash:95229dccd138*.html"),
        (
            ("docstring_section_style", "spacy"),
            ("parse_arguments", True),
            ("show_docstring_examples", False),
        ): external("hash:060c82061754*.html"),
        (
            ("docstring_section_style", "spacy"),
            ("parse_arguments", False),
            ("show_docstring_examples", False),
        ): external("hash:41c8b32f285b*.html"),
    }
)
docstring_class = snapshot(
    {
        (
            ("merge_constructor_into_class", False),
            ("show_docstring_description", False),
            ("show_docstring_properties", False),
        ): external("hash:5456fbf52eeb*.html"),
        (
            ("merge_constructor_into_class", False),
            ("show_docstring_description", True),
            ("show_docstring_properties", False),
        ): external("hash:3e05c4944e32*.html"),
        (
            ("merge_constructor_into_class", False),
            ("show_docstring_description", True),
            ("show_docstring_properties", True),
        ): external("hash:728b27435e27*.html"),
        (
            ("merge_constructor_into_class", True),
            ("show_docstring_description", False),
            ("show_docstring_properties", False),
        ): external("hash:a09692b9e88b*.html"),
        (
            ("merge_constructor_into_class", True),
            ("show_docstring_description", True),
            ("show_docstring_properties", False),
        ): external("hash:01f6c0b87e62*.html"),
        (
            ("merge_constructor_into_class", True),
            ("show_docstring_description", False),
            ("show_docstring_properties", True),
        ): external("hash:ecbf33cabf9e*.html"),
        (
            ("merge_constructor_into_class", True),
            ("show_docstring_description", True),
            ("show_docstring_properties", True),
        ): external("hash:4616416566ed*.html"),
        (
            ("merge_constructor_into_class", False),
            ("show_docstring_description", False),
            ("show_docstring_properties", True),
        ): external("hash:e2c28ed21974*.html"),
    }
)
docstring_namespace = snapshot(
    {
        (
            ("show_docstring_classes", False),
            ("show_docstring_functions", True),
            ("show_docstring_namespaces", True),
        ): external("hash:58231283a21b*.html"),
        (
            ("show_docstring_classes", True),
            ("show_docstring_functions", False),
            ("show_docstring_namespaces", True),
        ): external("hash:eff17893c2f4*.html"),
        (
            ("show_docstring_classes", False),
            ("show_docstring_functions", False),
            ("show_docstring_namespaces", False),
        ): external("hash:69a8fb86a5a0*.html"),
        (
            ("show_docstring_classes", True),
            ("show_docstring_functions", False),
            ("show_docstring_namespaces", False),
        ): external("hash:75ad88fd5e72*.html"),
        (
            ("show_docstring_classes", True),
            ("show_docstring_functions", True),
            ("show_docstring_namespaces", True),
        ): external("hash:65a020088c64*.html"),
        (
            ("show_docstring_classes", False),
            ("show_docstring_functions", False),
            ("show_docstring_namespaces", True),
        ): external("hash:32281dd57f02*.html"),
        (
            ("show_docstring_classes", True),
            ("show_docstring_functions", True),
            ("show_docstring_namespaces", False),
        ): external("hash:16747e11c170*.html"),
        (
            ("show_docstring_classes", False),
            ("show_docstring_functions", True),
            ("show_docstring_namespaces", False),
        ): external("hash:1467747d65f3*.html"),
    }
)
docstring_function = snapshot(
    {
        (
            ("show_docstring_input_arguments", False),
            ("show_docstring_name_value_arguments", True),
            ("show_docstring_output_arguments", False),
        ): external("hash:2bdff1db2364*.html"),
        (
            ("show_docstring_input_arguments", False),
            ("show_docstring_name_value_arguments", False),
            ("show_docstring_output_arguments", False),
        ): external("hash:e050e7273030*.html"),
        (
            ("show_docstring_input_arguments", True),
            ("show_docstring_name_value_arguments", True),
            ("show_docstring_output_arguments", False),
        ): external("hash:b5abfe8044cc*.html"),
        (
            ("show_docstring_input_arguments", True),
            ("show_docstring_name_value_arguments", False),
            ("show_docstring_output_arguments", False),
        ): external("hash:cc35a213cd17*.html"),
        (
            ("show_docstring_input_arguments", False),
            ("show_docstring_name_value_arguments", True),
            ("show_docstring_output_arguments", True),
        ): external("hash:c6fc804d12cd*.html"),
        (
            ("show_docstring_input_arguments", True),
            ("show_docstring_name_value_arguments", True),
            ("show_docstring_output_arguments", True),
        ): external("hash:053429d89158*.html"),
        (
            ("show_docstring_input_arguments", True),
            ("show_docstring_name_value_arguments", False),
            ("show_docstring_output_arguments", True),
        ): external("hash:ff57d45ed3b9*.html"),
        (
            ("show_docstring_input_arguments", False),
            ("show_docstring_name_value_arguments", False),
            ("show_docstring_output_arguments", True),
        ): external("hash:6f2137b9ad18*.html"),
    }
)

docstring_style = snapshot(
    {
        (("docstring_style", "google"),): external("hash:f55d6bb2445a*.html"),
        (("docstring_style", "numpy"),): external("hash:bc31b4ef3ece*.html"),
        (("docstring_style", None),): external("hash:c0e27b1c2fd2*.html"),
        (("docstring_style", "sphinx"),): external("hash:56d44149e879*.html"),
    }
)

signatures = snapshot(
    {
        (
            ("separate_signature", True),
            ("show_signature_annotations", False),
            ("signature_crossrefs", True),
        ): external("hash:c0dfd29713ed*.html"),
        (
            ("separate_signature", True),
            ("show_signature_annotations", True),
            ("signature_crossrefs", False),
        ): external("hash:43dc7cbecc65*.html"),
        (
            ("separate_signature", False),
            ("show_signature_annotations", False),
            ("signature_crossrefs", False),
        ): external("hash:c6b58a620bda*.html"),
        (
            ("separate_signature", False),
            ("show_signature_annotations", True),
            ("signature_crossrefs", True),
        ): external("hash:bfd68cee0e92*.html"),
        (
            ("separate_signature", True),
            ("show_signature_annotations", True),
            ("signature_crossrefs", True),
        ): external("hash:eac5703b19c0*.html"),
        (
            ("separate_signature", True),
            ("show_signature_annotations", False),
            ("signature_crossrefs", False),
        ): external("hash:f6c6d9263e1c*.html"),
        (
            ("separate_signature", False),
            ("show_signature_annotations", False),
            ("signature_crossrefs", True),
        ): external("hash:394b9f67b66b*.html"),
        (
            ("separate_signature", False),
            ("show_signature_annotations", True),
            ("signature_crossrefs", False),
        ): external("hash:d4800ac98a81*.html"),
    }
)
