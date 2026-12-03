
#include <SFML/Graphics.hpp>
#include <optional>
#include <vector>
#include <string>
#include <iostream>
#include <stdexcept>

// ============================================
// CONFIGURACION
// ============================================

const unsigned int ANCHO_VENTANA = 800;
const unsigned int ALTO_VENTANA = 600;

const int TAM_CASILLA = 30;

const int COLUMNAS = 25;
const int FILAS = 16;

const float INICIO_X = 20.f;
const float INICIO_Y = 70.f;

const float ANCHO_TABLERO = COLUMNAS * TAM_CASILLA;
const float ALTO_TABLERO = FILAS * TAM_CASILLA;

// ============================================
// ESTADOS DEL JUEGO
// ============================================

enum class EstadoJuego
{
    Inicio,
    Jugando,
    GameOver
};

// ============================================
// DATOS QUE RECIBE LA INTERFAZ
// ============================================

struct DatosJuego
{
    EstadoJuego estado = EstadoJuego::Inicio;

    // Posiciones de los segmentos de la serpiente
    std::vector<sf::Vector2i> serpiente;

    // Posicion de la comida
    sf::Vector2i comida{12, 8};

    // Puntuacion actual
    int puntuacion = 0;
};

// ============================================
// CLASE DE LA INTERFAZ
// ============================================

class InterfazSnake
{
private:

    // Fuente
    sf::Font fuente;

    // Textos
    std::optional<sf::Text> titulo;
    std::optional<sf::Text> marcador;
    std::optional<sf::Text> mensajeInicio;
    std::optional<sf::Text> mensajeGameOver;
    std::optional<sf::Text> mensajeReinicio;

    // Paneles y tablero
    sf::RectangleShape marco;
    sf::RectangleShape panelMarcador;
    sf::RectangleShape panelEstado;

    // Colores
    sf::Color fondo{80, 170, 80};
    sf::Color lineas{50, 130, 50};
    sf::Color verdeOscuro{20, 80, 30};

    // ========================================
    // CREAR ELEMENTOS
    // ========================================

    void crearElementos()
    {
        // Titulo
        titulo.emplace(fuente, "SNAKE GAME", 30);
        titulo->setFillColor(sf::Color::White);
        titulo->setPosition({20.f, 15.f});

        // Marcador
        marcador.emplace(fuente, "PUNTOS: 0", 24);
        marcador->setFillColor(sf::Color::White);
        marcador->setPosition({620.f, 15.f});

        // Mensaje de inicio
        mensajeInicio.emplace(
            fuente,
            "PRESIONA ENTER PARA COMENZAR",
            22
        );

        mensajeInicio->setFillColor(sf::Color::White);
        mensajeInicio->setPosition({190.f, 285.f});

        // Mensaje Game Over
        mensajeGameOver.emplace(
            fuente,
            "GAME OVER",
            40
        );

        mensajeGameOver->setFillColor(sf::Color::Red);
        mensajeGameOver->setPosition({310.f, 255.f});

        // Mensaje de reinicio
        mensajeReinicio.emplace(
            fuente,
            "PARTIDA TERMINADA",
            22
        );

        mensajeReinicio->setFillColor(sf::Color::White);
        mensajeReinicio->setPosition({290.f, 310.f});

        // Marco del tablero
        marco.setSize({ANCHO_TABLERO, ALTO_TABLERO});
        marco.setPosition({INICIO_X, INICIO_Y});
        marco.setFillColor(sf::Color::Transparent);
        marco.setOutlineThickness(3.f);
        marco.setOutlineColor(verdeOscuro);

        // Panel del marcador
        panelMarcador.setSize({160.f, 45.f});
        panelMarcador.setPosition({610.f, 10.f});
        panelMarcador.setFillColor(verdeOscuro);
        panelMarcador.setOutlineThickness(2.f);
        panelMarcador.setOutlineColor(sf::Color::White);

        // Panel de los mensajes
        panelEstado.setSize({500.f, 100.f});
        panelEstado.setPosition({150.f, 250.f});
        panelEstado.setFillColor(verdeOscuro);
        panelEstado.setOutlineThickness(2.f);
        panelEstado.setOutlineColor(sf::Color::White);
    }

    // ========================================
    // DIBUJAR CUADRICULA
    // ========================================

    void dibujarCuadricula(sf::RenderWindow& ventana)
    {
        // Lineas verticales
        for (int x = 0; x <= COLUMNAS; x++)
        {
            sf::RectangleShape linea({1.f, ALTO_TABLERO});

            linea.setPosition({
                INICIO_X + x * TAM_CASILLA,
                INICIO_Y
            });

            linea.setFillColor(lineas);
            ventana.draw(linea);
        }

        // Lineas horizontales
        for (int y = 0; y <= FILAS; y++)
        {
            sf::RectangleShape linea({ANCHO_TABLERO, 1.f});

            linea.setPosition({
                INICIO_X,
                INICIO_Y + y * TAM_CASILLA
            });

            linea.setFillColor(lineas);
            ventana.draw(linea);
        }
    }

    // ========================================
    // DIBUJAR SERPIENTE
    // ========================================

    void dibujarSerpiente(
        sf::RenderWindow& ventana,
        const std::vector<sf::Vector2i>& posiciones
    )
    {
        for (std::size_t i = 0; i < posiciones.size(); i++)
        {
            sf::RectangleShape segmento({
                static_cast<float>(TAM_CASILLA - 2),
                static_cast<float>(TAM_CASILLA - 2)
            });

            if (i == 0)
            {
                segmento.setFillColor(sf::Color::Blue);
            }
            else
            {
                segmento.setFillColor(sf::Color(30, 90, 220));
            }

            float x = INICIO_X + posiciones[i].x * TAM_CASILLA + 1.f;
            float y = INICIO_Y + posiciones[i].y * TAM_CASILLA + 1.f;

            segmento.setPosition({x, y});

            ventana.draw(segmento);
        }
    }

    // ========================================
    // DIBUJAR COMIDA
    // ========================================

    void dibujarComida(
        sf::RenderWindow& ventana,
        sf::Vector2i posicion
    )
    {
        sf::RectangleShape comida({
            static_cast<float>(TAM_CASILLA - 10),
            static_cast<float>(TAM_CASILLA - 10)
        });

        comida.setFillColor(sf::Color::Red);

        float x = INICIO_X + posicion.x * TAM_CASILLA + 5.f;
        float y = INICIO_Y + posicion.y * TAM_CASILLA + 5.f;

        comida.setPosition({x, y});

        ventana.draw(comida);
    }

    // ========================================
    // DIBUJAR MARCADOR
    // ========================================

    void dibujarMarcador(
        sf::RenderWindow& ventana,
        int puntuacion
    )
    {
        marcador->setString(
            "PUNTOS: " + std::to_string(puntuacion)
        );

        ventana.draw(panelMarcador);
        ventana.draw(*marcador);
    }

    // ========================================
    // DIBUJAR PANTALLA DE INICIO
    // ========================================

    void dibujarInicio(sf::RenderWindow& ventana)
    {
        ventana.draw(panelEstado);
        ventana.draw(*mensajeInicio);
    }

    // ========================================
    // DIBUJAR GAME OVER
    // ========================================

    void dibujarGameOver(sf::RenderWindow& ventana)
    {
        ventana.draw(panelEstado);
        ventana.draw(*mensajeGameOver);
        ventana.draw(*mensajeReinicio);
    }

public:

    // ========================================
    // CONSTRUCTOR
    // ========================================

    InterfazSnake()
    {
        if (!fuente.openFromFile("arial.ttf"))
        {
            throw std::runtime_error(
                "No se pudo cargar arial.ttf"
            );
        }

        crearElementos();
    }

    // ========================================
    // DIBUJAR TODA LA INTERFAZ
    // ========================================

    void dibujar(
        sf::RenderWindow& ventana,
        const DatosJuego& datos
    )
    {
        ventana.clear(fondo);

        dibujarCuadricula(ventana);

        ventana.draw(marco);
        ventana.draw(*titulo);

        if (datos.estado == EstadoJuego::Jugando ||
            datos.estado == EstadoJuego::GameOver)

        {
            dibujarSerpiente(ventana, datos.serpiente);
            dibujarComida(ventana, datos.comida);
        }

        dibujarMarcador(ventana, datos.puntuacion);

        if (datos.estado == EstadoJuego::Inicio)
        {
            dibujarInicio(ventana);
        }
        else if (datos.estado == EstadoJuego::GameOver)
        {
            dibujarGameOver(ventana);
        }

        ventana.display();
    }
};

// ============================================
// PROGRAMA PRINCIPAL
// ============================================

int main()
{
    sf::RenderWindow ventana(
        sf::VideoMode({
            ANCHO_VENTANA,
            ALTO_VENTANA
        }),
        "Snake - C++"
    );

    try
    {
        InterfazSnake interfaz;

        // ------------------------------------
        // DATOS DE PRUEBA
        // ------------------------------------

        DatosJuego datos;

        datos.estado = EstadoJuego::Jugando;

        datos.serpiente = {
            {4, 4},
            {3, 4},
            {2, 4}
        };

        datos.comida = {12, 8};
        datos.puntuacion = 0;

        // ------------------------------------
        // BUCLE PRINCIPAL
        // ------------------------------------

        while (ventana.isOpen())
        {
            while (const std::optional evento = ventana.pollEvent())
            {
                if (evento->is<sf::Event::Closed>())
                {
                    ventana.close();
                }
            }

            interfaz.dibujar(ventana, datos);
        }
    }
    catch (const std::exception& error)
    {
        std::cerr << error.what() << '\n';
        return -1;
    }

    return 0;
}
